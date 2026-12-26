---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider operations (cognito-identity-provider) (part 1/4)

## Signature / Usage

Operations of `cognito-identity-provider` (sdkId `Cognito Identity Provider`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddCustomAttributes`

- Adds additional user attributes to the user pool schema. Custom attributes can be mutable or immutable and have a `custom:` or `dev:` prefix. For more information, see [Custom attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-custom-attributes).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AddCustomAttributes`
- CLI: `aws cognito-idp add-custom-attributes`
- boto3: `add_custom_attributes` (client `cognito-idp`)
- IAM actions: `cognito-idp:AddCustomAttributes`

Request (`AddCustomAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to add custom attributes. |
| `CustomAttributes` | list<[SchemaAttributeType](shapes-2.md#schemaattributetype)> | yes | length 1..25 | An array of custom attribute names and other properties. Sets the following characteristics:<br>AttributeDataType<br>The expected data type. Can be a string, a number, a date and time, or a boolean.<br>Mutable<br>If true, you can grant app clients write access to the attribute value. If false, the attribute value can only be set up on sign-up or administrator creation of users.<br>Name<br>The attribute name. For an attribute like `custom:myAttribute`, enter `myAttribute` for this field.<br>Required<br>When true, users who sign up or are created must set a value for the attribute.<br>NumberAttributeConstraints<br>The minimum and maximum length of accepted values for a `Number`-type attribute.<br>StringAttributeConstraints<br>The minimum and maximum length of accepted values for a `String`-type attribute.<br>DeveloperOnlyAttribute<br>This legacy option creates an attribute with a `dev:` prefix. You can only set the value of a developer-only attribute with administrative IAM credentials. |

Response (`AddCustomAttributesResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserImportInProgressException`](shapes-2.md#userimportinprogressexception)

### `AddUserPoolClientSecret`

- Creates a new client secret for an existing confidential user pool app client. Supports up to 2 active secrets per app client for zero-downtime credential rotation workflows.<br>`DescribeUserPoolClient` and `UpdateUserPoolClient` don't return secrets that you add with this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AddUserPoolClientSecret`
- CLI: `aws cognito-idp add-user-pool-client-secret`
- boto3: `add_user_pool_client_secret` (client `cognito-idp`)
- IAM actions: `cognito-idp:AddUserPoolClientSecret`

Request (`AddUserPoolClientSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client for which you want to create a new secret. |
| `ClientSecret` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | The client secret value you want to use. If you don't provide this parameter, Amazon Cognito generates a secure secret for you. |

Response (`AddUserPoolClientSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientSecretDescriptor` | [ClientSecretDescriptorType](shapes-1.md#clientsecretdescriptortype) |  | The details of the newly created client secret, including its unique identifier and creation timestamp. The ClientSecretValue is only returned when Amazon Cognito generates the secret. For custom secrets that you provide, the ClientSecretValue is not included in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `AdminAddUserToGroup`

- Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and populates a `cognito:groups` claim to their access and identity tokens.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminAddUserToGroup`
- CLI: `aws cognito-idp admin-add-user-to-group`
- boto3: `admin_add_user_to_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminAddUserToGroup`

Request (`AdminAddUserToGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the group that you want to add the user to. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group that you want to add your user to. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminConfirmSignUp`

- Confirms user sign-up as an administrator.<br>This request sets a user account active in a user pool that [requires confirmation of new user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#signing-up-users-in-your-app-and-confirming-them-as-admin) before they can sign in. You can configure your user pool to not send confirmation codes to new users and instead confirm them with this API operation on the back end.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)<br>To configure your user pool to require administrative confirmation of users, set `AllowAdminCreateUserOnly` to `true` in a `CreateUserPool` or `UpdateUserPool` request.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminConfirmSignUp`
- CLI: `aws cognito-idp admin-confirm-sign-up`
- boto3: `admin_confirm_sign_up` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminConfirmSignUp`

Request (`AdminConfirmSignUpRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to confirm a user's sign-up request. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`AdminConfirmSignUpResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyFailedAttemptsException`](shapes-2.md#toomanyfailedattemptsexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminCreateUser`

- Creates a new user in the specified user pool.<br>If `MessageAction` isn't set, the default is to send a welcome message via email or phone (SMS).<br>This message is based on a template that you configured in your call to create or update a user pool. This template includes your custom sign-up instructions and placeholders for user name and temporary password.<br>Alternatively, you can call `AdminCreateUser` with `SUPPRESS` for the `MessageAction` parameter, and Amazon Cognito won't send any email.<br>In either case, if the user has a password, they will be in the `FORCE_CHANGE_PASSWORD` state until they sign in and set their password. Your invitation message template must have the `{####}` password placeholder if your users have passwords. If your template doesn't have this placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message template and resend the password with a new `AdminCreateUser` request with a `MessageAction` value of `RESEND`.<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminCreateUser`
- CLI: `aws cognito-idp admin-create-user`
- boto3: `admin_create_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminCreateUser`

Request (`AdminCreateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create a user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The value that you want to set as the username sign-in attribute. The following conditions apply to the username parameter.<br>- The username can't be a duplicate of another username in the same user pool.<br>- You can't change the value of a username after you create it.<br>- You can only provide a value if usernames are a valid sign-in attribute for your user pool. If your user pool only supports phone numbers or email addresses as sign-in attributes, Amazon Cognito automatically generates a username value. For more information, see [Customizing sign-in attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-aliases). |
| `UserAttributes` | list<[AttributeType](shapes-1.md#attributetype)> | no |  | An array of name-value pairs that contain user attributes and attribute values to be set for the user to be created. You can create a user without specifying any attributes other than `Username`. However, any attributes that you specify as required (when creating a user pool or in the Attributes tab of the console) either you should supply (in your call to `AdminCreateUser`) or the user should supply (when they sign up in response to your welcome message).<br>For custom attributes, you must prepend the `custom:` prefix to the attribute name.<br>To send a message inviting the user to sign up, you must specify the user's email address or phone number. You can do this in your call to AdminCreateUser or in the Users tab of the Amazon Cognito console for managing your user pools.<br>You must also provide an email address or phone number when you expect the user to do passwordless sign-in with an email or SMS OTP. These attributes must be provided when passwordless options are the only available, or when you don't submit a `TemporaryPassword`.<br>In your `AdminCreateUser` request, you can set the `email_verified` and `phone_number_verified` attributes to `true`. The following conditions apply:<br>email<br>The email address where you want the user to receive their confirmation code and username. You must provide a value for `email` when you want to set `email_verified` to `true`, or if you set `EMAIL` in the `DesiredDeliveryMediums` parameter.<br>phone_number<br>The phone number where you want the user to receive their confirmation code and username. You must provide a value for `phone_number` when you want to set `phone_number_verified` to `true`, or if you set `SMS` in the `DesiredDeliveryMediums` parameter. |
| `ValidationData` | list<[AttributeType](shapes-1.md#attributetype)> | no |  | Temporary user attributes that contribute to the outcomes of your pre sign-up Lambda trigger. This set of key-value pairs are for custom validation of information that you collect from your users but don't need to retain.<br>Your Lambda function can analyze this additional data and act on it. Your function can automatically confirm and verify select users or perform external API operations like logging user attributes and validation data to Amazon CloudWatch Logs.<br>For more information about the pre sign-up Lambda trigger, see [Pre sign-up Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-sign-up.html). |
| `TemporaryPassword` | string | no | length 0..256; pattern `^[\S]+$`; sensitive | The user's temporary password. This password must conform to the password policy that you specified when you created the user pool.<br>The exception to the requirement for a password is when your user pool supports passwordless sign-in with email or SMS OTPs. To create a user with no password, omit this parameter or submit a blank value. You can only create a passwordless user when passwordless sign-in is available.<br>The temporary password is valid only once. To complete the Admin Create User flow, the user must enter the temporary password in the sign-in page, along with a new password to be used in all future sign-ins.<br>If you don't specify a value, Amazon Cognito generates one for you unless you have passwordless options active for your user pool.<br>The temporary password can only be used until the user account expiration limit that you set for your user pool. To reset the account after that time limit, you must call `AdminCreateUser` again and specify `RESEND` for the `MessageAction` parameter. |
| `ForceAliasCreation` | boolean | no | model default `false` | This parameter is used only if the `phone_number_verified` or `email_verified` attribute is set to `True`. Otherwise, it is ignored.<br>If this parameter is set to `True` and the phone number or email address specified in the `UserAttributes` parameter already exists as an alias with a different user, this request migrates the alias from the previous user to the newly-created user. The previous user will no longer be able to log in using that alias.<br>If this parameter is set to `False`, the API throws an `AliasExistsException` error if the alias already exists. The default value is `False`. |
| `MessageAction` | [MessageActionType](shapes-1.md#messageactiontype) | no |  | Set to `RESEND` to resend the invitation message to a user that already exists, and to reset the temporary-password duration with a new temporary password. Set to `SUPPRESS` to suppress sending the message. You can specify only one value. |
| `DesiredDeliveryMediums` | list<[DeliveryMediumType](shapes-1.md#deliverymediumtype)> | no |  | Specify `EMAIL` if email will be used to send the welcome message. Specify `SMS` if the phone number will be used. The default value is `SMS`. You can specify more than one value. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`AdminCreateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `User` | [UserType](shapes-2.md#usertype) |  | The new user's profile details. |

Errors: [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PreconditionNotMetException`](shapes-2.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UnsupportedUserStateException`](shapes-2.md#unsupporteduserstateexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UsernameExistsException`](shapes-2.md#usernameexistsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminDeleteSoftwareToken`

- Deletes a user's registered time-based one-time password (TOTP) multi-factor authentication (MFA) factor, also known as a software token. After this operation, the user can no longer sign in with TOTP MFA, and can register a new TOTP factor with `AssociateSoftwareToken`. Use this operation when a user loses access to their TOTP-generating device, for example, a lost or reset phone, and needs to register a new one.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminDeleteSoftwareToken`
- CLI: `aws cognito-idp admin-delete-software-token`
- boto3: `admin_delete_software_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminDeleteSoftwareToken`

Request (`AdminDeleteSoftwareTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the user's software token. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminDeleteSoftwareTokenResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminDeleteUser`

- Deletes a user profile in your user pool.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminDeleteUser`
- CLI: `aws cognito-idp admin-delete-user`
- boto3: `admin_delete_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminDeleteUser`

Request (`AdminDeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminDeleteUserAttributes`

- Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The next ID token that the user receives will no longer have the deleted attributes.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminDeleteUserAttributes`
- CLI: `aws cognito-idp admin-delete-user-attributes`
- boto3: `admin_delete_user_attributes` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminDeleteUserAttributes`

Request (`AdminDeleteUserAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete user attributes. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `UserAttributeNames` | list<string> | yes |  | An array of strings representing the user attribute names you want to delete.<br>For custom attributes, you must prepend the `custom:` prefix to the attribute name. |

Response (`AdminDeleteUserAttributesResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminDisableProviderForUser`

- Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that user and an existing user is removed. When the external user signs in again, and the user is no longer attached to the previously linked `DestinationUser`, the user must create a new user account.<br>The value of `ProviderName` must match the name of a user pool IdP.<br>To deactivate a local user, set `ProviderName` to `Cognito` and the `ProviderAttributeName` to `Cognito_Subject`. The `ProviderAttributeValue` must be user's local username.<br>The `ProviderAttributeName` must always be `Cognito_Subject` for social IdPs. The `ProviderAttributeValue` must always be the exact subject that was used when the user was originally linked as a source user.<br>For de-linking a SAML identity, there are two scenarios. If the linked identity has not yet been used to sign in, the `ProviderAttributeName` and `ProviderAttributeValue` must be the same values that were used for the `SourceUser` when the identities were originally linked using `AdminLinkProviderForUser` call. This is also true if the linking was done with `ProviderAttributeName` set to `Cognito_Subject`. If the user has already signed in, the `ProviderAttributeName` must be `Cognito_Subject` and `ProviderAttributeValue` must be the `NameID` from their SAML assertion.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminDisableProviderForUser`
- CLI: `aws cognito-idp admin-disable-provider-for-user`
- boto3: `admin_disable_provider_for_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminDisableProviderForUser`

Request (`AdminDisableProviderForUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 0..131072 | The ID of the user pool where you want to delete the user's linked identities. |
| `User` | [ProviderUserIdentifierType](shapes-2.md#provideruseridentifiertype) | yes |  | The user profile that you want to delete a linked identity from. |

Response (`AdminDisableProviderForUserResponse`):

(no members)

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminDisableUser`

- Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but still appears in the responses to `ListUsers` API requests.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminDisableUser`
- CLI: `aws cognito-idp admin-disable-user`
- boto3: `admin_disable_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminDisableUser`

Request (`AdminDisableUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to disable the user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminDisableUserResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminEnableUser`

- Activates sign-in for a user profile that previously had sign-in access disabled.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminEnableUser`
- CLI: `aws cognito-idp admin-enable-user`
- boto3: `admin_enable_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminEnableUser`

Request (`AdminEnableUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to activate sign-in for the user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminEnableUserResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminForgetDevice`

- Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no longer complete device authentication with that device and when applicable, must submit MFA codes again. For more information, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminForgetDevice`
- CLI: `aws cognito-idp admin-forget-device`
- boto3: `admin_forget_device` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminForgetDevice`

Request (`AdminForgetDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where the device owner is a user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The key ID of the device that you want to delete. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminGetDevice`

- Given the device key, returns details for a user's device. For more information, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminGetDevice`
- CLI: `aws cognito-idp admin-get-device`
- boto3: `admin_get_device` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminGetDevice`

Request (`AdminGetDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The key of the device that you want to delete. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where the device owner is a user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminGetDeviceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Device` | [DeviceType](shapes-1.md#devicetype) |  | Details of the requested device. Includes device information, last-accessed and created dates, and the device key. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `AdminGetUser`

- Given a username, returns details about a user profile in a user pool. You can specify alias attributes in the `Username` request parameter.<br>This operation contributes to your monthly active user (MAU) count for the purpose of billing.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminGetUser`
- CLI: `aws cognito-idp admin-get-user`
- boto3: `admin_get_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminGetUser`

Request (`AdminGetUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to get information about the user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminGetUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Username` | string | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The username of the user that you requested. |
| `UserAttributes` | list<[AttributeType](shapes-1.md#attributetype)> |  | An array of name-value pairs of user attributes and their values, for example `"email": "testuser@example.com"`. |
| `UserCreateDate` | timestamp |  | The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `UserLastModifiedDate` | timestamp |  | The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java `Date` object. |
| `Enabled` | boolean | model default `false` | Indicates whether the user is activated for sign-in. |
| `UserStatus` | [UserStatusType](shapes-2.md#userstatustype) |  | The user's status. Can be one of the following:<br>- UNCONFIRMED - User has been created but not confirmed.<br>- CONFIRMED - User has been confirmed.<br>- UNKNOWN - User status isn't known.<br>- RESET_REQUIRED - User is confirmed, but the user must request a code and reset their password before they can sign in.<br>- FORCE_CHANGE_PASSWORD - The user is confirmed and the user can sign in using a temporary password, but on first sign-in, the user must change their password to a new value before doing anything else.<br>- EXTERNAL_PROVIDER - The user signed in with a third-party identity provider. |
| `MFAOptions` | list<[MFAOptionType](shapes-1.md#mfaoptiontype)> |  | This response parameter is no longer supported. It provides information only about SMS MFA configurations. It doesn't provide information about time-based one-time password (TOTP) software token MFA configurations. To look up information about either type of MFA configuration, use UserMFASettingList instead. |
| `PreferredMfaSetting` | string | length 0..131072 | The user's preferred MFA. Users can prefer SMS message, email message, or TOTP MFA. |
| `UserMFASettingList` | list<string> |  | The MFA options that are activated for the user. The possible values in this list are `SMS_MFA`, `EMAIL_OTP`, and `SOFTWARE_TOKEN_MFA`. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminGetUserAuthFactors`

- Lists the authentication options for a user in a user pool. Returns the following:<br>- The user's multi-factor authentication (MFA) preferences.<br>- The user's options for choice-based authentication with the `USER_AUTH` flow.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminGetUserAuthFactors`
- CLI: `aws cognito-idp admin-get-user-auth-factors`
- boto3: `admin_get_user_auth_factors` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminGetUserAuthFactors`

Request (`AdminGetUserAuthFactorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to get information about the user's authentication factors. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminGetUserAuthFactorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Username` | string | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user who is eligible for the authentication factors in the response. |
| `PreferredMfaSetting` | string | length 0..131072 | The challenge method that Amazon Cognito returns to the user in response to sign-in requests. Users can prefer SMS message, email message, or TOTP MFA. |
| `UserMFASettingList` | list<string> |  | The MFA options that are activated for the user. The possible values in this list are `SMS_MFA`, `EMAIL_OTP`, and `SOFTWARE_TOKEN_MFA`. |
| `ConfiguredUserAuthFactors` | list<[AuthFactorType](shapes-1.md#authfactortype)> | length 0..8 | The authentication types that are available to the user with `USER_AUTH` sign-in, for example `["PASSWORD", "WEB_AUTHN"]`.<br>`PASSWORD` can only be used as a first authentication factor. `SOFTWARE_TOKEN` can only be used as an MFA factor. `EMAIL_OTP`, `SMS_OTP`, and `WEB_AUTHN` can be used as either a first authentication factor or an MFA factor. `WEB_AUTHN` is available as an MFA factor only when passkey MFA is enabled at the user pool level. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminInitiateAuth`

- Starts sign-in for applications with a server-side component, for example a traditional web application. This operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify must be supported in your app client configuration. For more information about authentication flows, see [Authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminInitiateAuth`
- CLI: `aws cognito-idp admin-initiate-auth`
- boto3: `admin_initiate_auth` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminInitiateAuth`

Request (`AdminInitiateAuthRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where the user wants to sign in. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where the user wants to sign in. |
| `AuthFlow` | [AuthFlowType](shapes-1.md#authflowtype) | yes |  | The authentication flow that you want to initiate. Each `AuthFlow` has linked `AuthParameters` that you must submit. The following are some example flows.<br>USER_AUTH<br>The entry point for [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice) with passwords, one-time passwords, and WebAuthn authenticators. Request a preferred authentication type or review available authentication types. From the offered authentication types, select one in a challenge response and then authenticate with that method in an additional challenge response. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>USER_SRP_AUTH<br>Username-password authentication with the Secure Remote Password (SRP) protocol. For more information, see [Use SRP password verification in custom authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow.html#Using-SRP-password-verification-in-custom-authentication-flow).<br>REFRESH_TOKEN_AUTH and REFRESH_TOKEN<br>Receive new ID and access tokens when you pass a `REFRESH_TOKEN` parameter with a valid refresh token as the value. For more information, see [Using the refresh token](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-refresh-token.html).<br>CUSTOM_AUTH<br>Custom authentication with Lambda triggers. For more information, see [Custom authentication challenge Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html).<br>ADMIN_USER_PASSWORD_AUTH<br>Server-side username-password authentication with the password sent directly in the request. For more information about client-side and server-side authentication, see [SDK authorization models](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html). |
| `AuthParameters` | map<string, string> | no | sensitive | The authentication parameters. These are inputs corresponding to the `AuthFlow` that you're invoking.<br>The following are some authentication flows and their parameters. Add a `SECRET_HASH` parameter if your app client has a client secret. Add `DEVICE_KEY` if you want to bypass multi-factor authentication with a remembered device.<br>USER_AUTH<br>- `USERNAME` (required)<br>- `PREFERRED_CHALLENGE`. If you don't provide a value for `PREFERRED_CHALLENGE`, Amazon Cognito responds with the `AvailableChallenges` parameter that specifies the available sign-in methods.<br>- `TARGET_ACR_VALUES`. An optional, space-separated list of the authentication context class reference (ACR) level URIs that you want the user to reach. List the levels in priority order, from highest to lowest. Amazon Cognito attempts the highest-priority level that the user can satisfy, and falls back through the list. Amazon Cognito ignores any value that it doesn't recognize. If none of the requested values are valid, Amazon Cognito returns an error.<br>Requesting step-up authentication with this parameter requires the Essentials or Plus feature plan. On a lower feature plan, AdminInitiateAuth returns a FeatureUnavailableInTierException. `USERNAME` is required. When you provide an `ACCESS_TOKEN`, you must also provide `TARGET_ACR_VALUES`. Amazon Cognito returns an error if you provide an `ACCESS_TOKEN` without `TARGET_ACR_VALUES`. The `USERNAME` that you provide must match the user that the `ACCESS_TOKEN` was issued for.<br>For more information about step-up authentication and how Amazon Cognito handles multi-factor authentication requirements, see [Step-up authentication with ACR and AMR](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-step-up-authentication.html) in the Amazon Cognito Developer Guide.<br>- `MAX_AGE`. An optional integer that sets the maximum number of seconds allowed since the user last authenticated. If the user's most recent authentication is older than this value, Amazon Cognito discards the authentication-methods credit from any access token that you provide and processes the request as a fresh authentication toward the target level. The access token itself remains valid.<br>USER_SRP_AUTH<br>- `USERNAME` (required)<br>- `SRP_A` (required)<br>ADMIN_USER_PASSWORD_AUTH<br>- `USERNAME` (required)<br>- `PASSWORD` (required)<br>REFRESH_TOKEN_AUTH/REFRESH_TOKEN<br>- `REFRESH_TOKEN`(required)<br>CUSTOM_AUTH<br>- `USERNAME` (required)<br>- `ChallengeName: SRP_A` (when preceding custom authentication with SRP authentication)<br>- `SRP_A: (An SRP_A value)` (when preceding custom authentication with SRP authentication)<br>For more information about `SECRET_HASH`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). For information about `DEVICE_KEY`, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>The `ClientMetadata` value is passed as input to the functions for only the following triggers:<br>- Pre signup<br>- Pre authentication<br>- User migration<br>This request also invokes the functions for the following triggers, but doesn't pass `ClientMetadata`:<br>- Post authentication<br>- Custom message<br>- Pre token generation<br>- Create auth challenge<br>- Define auth challenge<br>- Custom email sender<br>- Custom SMS sender<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `ContextData` | [ContextDataType](shapes-1.md#contextdatatype) | no |  | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `Session` | string | no | length 20..4096; sensitive | The optional session ID from a `ConfirmSignUp` API request. You can sign in a user directly from the sign-up process with an `AuthFlow` of `USER_AUTH` and `AuthParameters` of `EMAIL_OTP` or `SMS_OTP`, depending on how your user pool sent the confirmation-code message. |

Response (`AdminInitiateAuthResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChallengeName` | [ChallengeNameType](shapes-1.md#challengenametype) |  | The name of the challenge that you're responding to with this call. This is returned in the `AdminInitiateAuth` response if you must pass another challenge.<br>Possible challenges include the following:<br>Note:<br>All of the following challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH` in the parameters. Include a `DEVICE_KEY` for device authentication.<br>- `WEB_AUTHN`: Respond to the challenge with the results of a successful authentication with a WebAuthn authenticator, or passkey, as `CREDENTIAL`. Examples of WebAuthn authenticators include biometric devices and security keys.<br>- `PASSWORD`: Respond with the user's password as `PASSWORD`.<br>- `PASSWORD_SRP`: Respond with the initial SRP secret as `SRP_A`.<br>- `SELECT_CHALLENGE`: Respond with a challenge selection as `ANSWER`. It must be one of the challenge types in the `AvailableChallenges` response parameter. Add the parameters of the selected challenge, for example `USERNAME` and `SMS_OTP`.<br>- `SMS_MFA`: Respond with the code that your user pool delivered in an SMS message, as `SMS_MFA_CODE`<br>- `EMAIL_MFA`: Respond with the code that your user pool delivered in an email message, as `EMAIL_MFA_CODE`<br>- `EMAIL_OTP`: Respond with the code that your user pool delivered in an email message, as `EMAIL_OTP_CODE` .<br>- `SMS_OTP`: Respond with the code that your user pool delivered in an SMS message, as `SMS_OTP_CODE`.<br>- `PASSWORD_VERIFIER`: Respond with the second stage of SRP secrets as `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP`.<br>- `CUSTOM_CHALLENGE`: This is returned if your custom authentication flow determines that the user should pass another challenge before tokens are issued. The parameters of the challenge are determined by your Lambda function and issued in the `ChallengeParameters` of a challenge response.<br>- `DEVICE_SRP_AUTH`: Respond with the initial parameters of device SRP authentication. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `DEVICE_PASSWORD_VERIFIER`: Respond with `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP` after client-side SRP calculations. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `NEW_PASSWORD_REQUIRED`: For users who are required to change their passwords after successful first login. Respond to this challenge with `NEW_PASSWORD` and any required attributes that Amazon Cognito returned in the `requiredAttributes` parameter. You can also set values for attributes that aren't required by your user pool and that your app client can write.<br>Amazon Cognito only returns this challenge for users who have temporary passwords. When you create passwordless users, you must provide values for all required attributes.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>- `MFA_SETUP`: For users who are required to setup an MFA factor before they can sign in. The MFA types activated for the user pool will be listed in the challenge parameters `MFAS_CAN_SETUP` value.<br>To set up time-based one-time password (TOTP) MFA, use the session returned in this challenge from `InitiateAuth` or `AdminInitiateAuth` as an input to `AssociateSoftwareToken`. Then, use the session returned by `VerifySoftwareToken` as an input to `RespondToAuthChallenge` or `AdminRespondToAuthChallenge` with challenge name `MFA_SETUP` to complete sign-in.<br>To set up SMS or email MFA, collect a `phone_number` or `email` attribute for the user. Then restart the authentication flow with an `InitiateAuth` or `AdminInitiateAuth` request. |
| `Session` | string | length 20..4096; sensitive | The session that must be passed to challenge-response requests. If an `AdminInitiateAuth` or `AdminRespondToAuthChallenge` API request results in another authentication challenge, Amazon Cognito returns a session ID and the parameters of the next challenge. Pass this session ID in the `Session` parameter of `AdminRespondToAuthChallenge`. |
| `ChallengeParameters` | map<string, string> |  | The parameters of an authentication challenge. Amazon Cognito returns challenge parameters as a guide to the responses your user or application must provide for the returned `ChallengeName`. Calculate responses to the challenge parameters and pass them in the `ChallengeParameters` of `AdminRespondToAuthChallenge`.<br>All challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH`.<br>In SRP challenges, Amazon Cognito returns the `username` attribute in `USER_ID_FOR_SRP` instead of any email address, preferred username, or phone number alias that you might have specified in your `AdminInitiateAuth` request. You must use the username and not an alias in the `ChallengeResponses` of your challenge response. |
| `AuthenticationResult` | [AuthenticationResultType](shapes-1.md#authenticationresulttype) |  | The outcome of successful authentication. This is only returned if the user pool has no additional challenges to return. If Amazon Cognito returns another challenge, the response includes `ChallengeName`, `ChallengeParameters`, and `Session` so that your user can answer the challenge. |
| `AvailableChallenges` | list<[ChallengeNameType](shapes-1.md#challengenametype)> |  | This response parameter lists the available authentication challenges that users can select from in [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice). For example, they might be able to choose between passkey authentication, a one-time password from an SMS message, and a traditional password. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`MFAMethodNotFoundException`](shapes-1.md#mfamethodnotfoundexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UnsupportedOperationException`](shapes-2.md#unsupportedoperationexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminLinkProviderForUser`

- Links an existing user account in a user pool, or `DestinationUser`, to an identity from an external IdP, or `SourceUser`, based on a specified attribute name and value from the external IdP.<br>This operation connects a local user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in with their IdP, they get access-control configuration from the local user profile. Linked local users can also sign in with SDK-based API operations like `InitiateAuth` after they sign in at least once through their IdP. For more information, see [Linking federated users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation-consolidate-users.html).<br>Note:<br>The maximum number of federated identities linked to a user is five.<br>Important:<br>Because this API allows a user with an external federated identity to sign in as a local user, it is critical that it only be used with external IdPs and linked attributes that you trust.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminLinkProviderForUser`
- CLI: `aws cognito-idp admin-link-provider-for-user`
- boto3: `admin_link_provider_for_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminLinkProviderForUser`

Request (`AdminLinkProviderForUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 0..131072 | The ID of the user pool where you want to link a federated identity. |
| `DestinationUser` | [ProviderUserIdentifierType](shapes-2.md#provideruseridentifiertype) | yes |  | The existing user in the user pool that you want to assign to the external IdP user account. This user can be a local (Username + Password) Amazon Cognito user pools user or a federated user (for example, a SAML or Facebook user). If the user doesn't exist, Amazon Cognito generates an exception. Amazon Cognito returns this user when the new user (with the linked IdP attribute) signs in.<br>For a native username + password user, the `ProviderAttributeValue` for the `DestinationUser` should be the username in the user pool. For a federated user, it should be the provider-specific `user_id`.<br>The `ProviderAttributeName` of the `DestinationUser` is ignored.<br>The `ProviderName` should be set to `Cognito` for users in Cognito user pools. |
| `SourceUser` | [ProviderUserIdentifierType](shapes-2.md#provideruseridentifiertype) | yes |  | An external IdP account for a user who doesn't exist yet in the user pool. This user must be a federated user (for example, a SAML or Facebook user), not another native user.<br>If the `SourceUser` is using a federated social IdP, such as Facebook, Google, or Login with Amazon, you must set the `ProviderAttributeName` to `Cognito_Subject`. For social IdPs, the `ProviderName` will be `Facebook`, `Google`, or `LoginWithAmazon`, and Amazon Cognito will automatically parse the Facebook, Google, and Login with Amazon tokens for `id`, `sub`, and `user_id`, respectively. The `ProviderAttributeValue` for the user must be the same value as the `id`, `sub`, or `user_id` value found in the social IdP token.<br>For OIDC, the `ProviderAttributeName` can be any mapped value from a claim in the ID token, or that your app retrieves from the `userInfo` endpoint. For SAML, the `ProviderAttributeName` can be any mapped value from a claim in the SAML assertion.<br>The following additional considerations apply to `SourceUser` for OIDC and SAML providers.<br>- You must map the claim to a user pool attribute in your IdP configuration, and set the user pool attribute name as the value of `ProviderAttributeName` in your `AdminLinkProviderForUser` request. For example, `email`.<br>- When you set `ProviderAttributeName` to `Cognito_Subject`, Amazon Cognito will automatically parse the default unique identifier found in the subject from the IdP token. |

Response (`AdminLinkProviderForUserResponse`):

(no members)

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminListDevices`

- Lists a user's registered devices. Remembered devices are used in authentication services where you offer a "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can bypass MFA while your application performs device SRP authentication on the back end. For more information, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminListDevices`
- CLI: `aws cognito-idp admin-list-devices`
- boto3: `admin_list_devices` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminListDevices`

Request (`AdminListDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where the device owner is a user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `Limit` | integer | no | range 0..60 | The maximum number of devices that you want Amazon Cognito to return in the response. |
| `PaginationToken` | string | no | length 1..; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`AdminListDevicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Devices` | list<[DeviceType](shapes-1.md#devicetype)> |  | An array of devices and their information. Each entry that's returned includes device information, last-accessed and created dates, and the device key. |
| `PaginationToken` | string | length 1..; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `AdminListGroupsForUser`

- Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminListGroupsForUser`
- CLI: `aws cognito-idp admin-list-groups-for-user`
- boto3: `admin_list_groups_for_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminListGroupsForUser`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Groups`, pageSize `Limit`

Request (`AdminListGroupsForUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to view a user's groups. |
| `Limit` | integer | no | range 0..60 | The maximum number of groups that you want Amazon Cognito to return in the response. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`AdminListGroupsForUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Groups` | list<[GroupType](shapes-1.md#grouptype)> |  | An array of groups and information about them. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminListUserAuthEvents`

- Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For more information, see [Viewing user event history](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-event-user-history).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminListUserAuthEvents`
- CLI: `aws cognito-idp admin-list-user-auth-events`
- boto3: `admin_list_user_auth_events` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminListUserAuthEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AuthEvents`, pageSize `MaxResults`

Request (`AdminListUserAuthEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The Id of the user pool that contains the user profile with the logged events. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `MaxResults` | integer | no | range 0..60 | The maximum number of authentication events to return. Returns 60 events if you set `MaxResults` to 0, or if you don't include a `MaxResults` parameter. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | This API operation returns a limited number of results. The pagination token is an identifier that you can present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of this token, you can paginate through the full list of items. |

Response (`AdminListUserAuthEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthEvents` | list<[AuthEventType](shapes-1.md#autheventtype)> |  | The response object. It includes the `EventID`, `EventType`, `CreationDate`, `EventRisk`, and `EventResponse`. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception), [`UserPoolAddOnNotEnabledException`](shapes-2.md#userpooladdonnotenabledexception)

### `AdminListUserSessions`

- Lists the active sessions for a specified user as an administrator. The response includes both token sessions and SSO sessions. Only active sessions are returned; revoked and expired sessions aren't included. Amazon Cognito returns all of a user's sessions in a single page of up to 125 sessions. The results are eventually consistent, and new sessions are typically included within a few seconds.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminListUserSessions`
- CLI: `aws cognito-idp admin-list-user-sessions`
- boto3: `admin_list_user_sessions` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminListUserSessions`
- Read-only

Request (`AdminListUserSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The username of the user whose sessions you want to list. |
| `NextToken` | string | no | length 1..131072; pattern `^[\S]+$` | A pagination token that Amazon Cognito returned in a previous response. Use this value to retrieve the next page of results if a `NextToken` was included in a prior response. |

Response (`AdminListUserSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Sessions` | list<[SessionDescriptionType](shapes-2.md#sessiondescriptiontype)> | length 0..125 | A list of the user's active sessions. Each element describes one token session or SSO session. |
| `NextToken` | string | length 1..131072; pattern `^[\S]+$` | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

Example from the model (`smithy.api#examples` of `AdminListUserSessions`, lines 4051-4091 of the model file, verbatim): Example list the active sessions of a user as an administrator

```json
          {
            "title": "Example list the active sessions of a user as an administrator",
            "documentation": "The following example lists the active sessions for the user testuser. The response contains one token session that originated from an SSO session, and the SSO session it came through.",
            "input": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "Username": "testuser"
            },
            "output": {
              "Sessions": [
                {
                  "SessionId": "tkna7b3c9d2e5f8g1h4j6k0m2n5p",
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
                  "OriginSessionId": "ssoq4r8s2t6u9v3w7x1y5z0a2b4c",
                  "IsCurrentSession": false
                },
                {
                  "SessionId": "ssoq4r8s2t6u9v3w7x1y5z0a2b4c",
                  "SessionType": "SSO",
                  "ClientId": "1example23456789",
                  "CreateDate": 1792368000.351,
                  "LastActiveDate": 1792537200.468,
                  "DeviceType": "Chrome 125 / macOS 15.0",
                  "LastIPAddress": "192.0.2.42",
                  "LastLocation": {
                    "City": "Seattle",
                    "Country": "United States"
                  },
                  "IsCurrentSession": false
                }
              ]
            }
          }
```

### `AdminRemoveUserFromGroup`

- Given a username and a group name, removes them from the group. User pool groups are identifiers that you can reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more information, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminRemoveUserFromGroup`
- CLI: `aws cognito-idp admin-remove-user-from-group`
- boto3: `admin_remove_user_from_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminRemoveUserFromGroup`

Request (`AdminRemoveUserFromGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the group and the user that you want to remove. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group that you want to remove the user from, for example `MyTestGroup`. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminResetUserPassword`

- Begins the password reset process. Sets the requested user’s account into a `RESET_REQUIRED` status, and sends them a password-reset code. Your user pool also sends the user a notification with a reset code and the information that their password has been reset. At sign-in, your application or the managed login session receives a challenge to complete the reset by confirming the code and setting a new password.<br>To use this API operation, your user pool must have self-service account recovery configured.<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminResetUserPassword`
- CLI: `aws cognito-idp admin-reset-user-password`
- boto3: `admin_reset_user_password` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminResetUserPassword`

Request (`AdminResetUserPasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to reset the user's password. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |
| `MessageAction` | [AdminResetUserPasswordMessageActionType](shapes-2.md#adminresetuserpasswordmessageactiontype) | no |  | Set to `SUPPRESS` to suppress sending the password-reset message. Set to `SEND`, or omit this parameter, to send the user a message with a password-reset code. You can specify only one value. |

Response (`AdminResetUserPasswordResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminRespondToAuthChallenge`

- Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device authentication that bypasses MFA, or for a custom authentication challenge. An `AdminRespondToAuthChallenge` API request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a response to an authentication challenge vary with the type of challenge.<br>For more information about custom authentication challenges, see [Custom authentication challenge Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-challenge.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminRespondToAuthChallenge`
- CLI: `aws cognito-idp admin-respond-to-auth-challenge`
- boto3: `admin_respond_to_auth_challenge` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminRespondToAuthChallenge`

Request (`AdminRespondToAuthChallengeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to respond to an authentication challenge. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where you initiated sign-in. |
| `ChallengeName` | [ChallengeNameType](shapes-1.md#challengenametype) | yes |  | The name of the challenge that you are responding to.<br>Possible challenges include the following:<br>Note:<br>All of the following challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH` in the parameters. Include a `DEVICE_KEY` for device authentication.<br>- `WEB_AUTHN`: Respond to the challenge with the results of a successful authentication with a WebAuthn authenticator, or passkey, as `CREDENTIAL`. Examples of WebAuthn authenticators include biometric devices and security keys.<br>- `PASSWORD`: Respond with the user's password as `PASSWORD`.<br>- `PASSWORD_SRP`: Respond with the initial SRP secret as `SRP_A`.<br>- `SELECT_CHALLENGE`: Respond with a challenge selection as `ANSWER`. It must be one of the challenge types in the `AvailableChallenges` response parameter. Add the parameters of the selected challenge, for example `USERNAME` and `SMS_OTP`.<br>- `SMS_MFA`: Respond with the code that your user pool delivered in an SMS message, as `SMS_MFA_CODE`<br>- `EMAIL_MFA`: Respond with the code that your user pool delivered in an email message, as `EMAIL_MFA_CODE`<br>- `EMAIL_OTP`: Respond with the code that your user pool delivered in an email message, as `EMAIL_OTP_CODE` .<br>- `SMS_OTP`: Respond with the code that your user pool delivered in an SMS message, as `SMS_OTP_CODE`.<br>- `PASSWORD_VERIFIER`: Respond with the second stage of SRP secrets as `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP`.<br>- `CUSTOM_CHALLENGE`: This is returned if your custom authentication flow determines that the user should pass another challenge before tokens are issued. The parameters of the challenge are determined by your Lambda function and issued in the `ChallengeParameters` of a challenge response.<br>- `DEVICE_SRP_AUTH`: Respond with the initial parameters of device SRP authentication. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `DEVICE_PASSWORD_VERIFIER`: Respond with `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP` after client-side SRP calculations. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `NEW_PASSWORD_REQUIRED`: For users who are required to change their passwords after successful first login. Respond to this challenge with `NEW_PASSWORD` and any required attributes that Amazon Cognito returned in the `requiredAttributes` parameter. You can also set values for attributes that aren't required by your user pool and that your app client can write.<br>Amazon Cognito only returns this challenge for users who have temporary passwords. When you create passwordless users, you must provide values for all required attributes.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>- `MFA_SETUP`: For users who are required to setup an MFA factor before they can sign in. The MFA types activated for the user pool will be listed in the challenge parameters `MFAS_CAN_SETUP` value.<br>To set up time-based one-time password (TOTP) MFA, use the session returned in this challenge from `InitiateAuth` or `AdminInitiateAuth` as an input to `AssociateSoftwareToken`. Then, use the session returned by `VerifySoftwareToken` as an input to `RespondToAuthChallenge` or `AdminRespondToAuthChallenge` with challenge name `MFA_SETUP` to complete sign-in.<br>To set up SMS or email MFA, collect a `phone_number` or `email` attribute for the user. Then restart the authentication flow with an `InitiateAuth` or `AdminInitiateAuth` request. |
| `ChallengeResponses` | map<string, string> | no | sensitive | The responses to the challenge that you received in the previous request. Each challenge has its own required response parameters. The following examples are partial JSON request bodies that highlight challenge-response parameters.<br>Important:<br>You must provide a SECRET_HASH parameter in all challenge responses to an app client that has a client secret. Include a `DEVICE_KEY` for device authentication.<br>SELECT_CHALLENGE<br>`"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "USERNAME": "[username]", "ANSWER": "[Challenge name]"}`<br>Available challenges are `PASSWORD`, `PASSWORD_SRP`, `EMAIL_OTP`, `SMS_OTP`, and `WEB_AUTHN`.<br>Complete authentication in the `SELECT_CHALLENGE` response for `PASSWORD`, `PASSWORD_SRP`, and `WEB_AUTHN`:<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "WEB_AUTHN", "USERNAME": "[username]", "CREDENTIAL": "[AuthenticationResponseJSON]"}`<br>See [AuthenticationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-authenticationresponsejson).<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "PASSWORD", "USERNAME": "[username]", "PASSWORD": "[password]"}`<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "PASSWORD_SRP", "USERNAME": "[username]", "SRP_A": "[SRP_A]"}`<br>For `SMS_OTP` and `EMAIL_OTP`, respond with the username and answer. Your user pool will send a code for the user to submit in the next challenge response.<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "SMS_OTP", "USERNAME": "[username]"}`<br>- `"ChallengeName": "SELECT_CHALLENGE", "ChallengeResponses": { "ANSWER": "EMAIL_OTP", "USERNAME": "[username]"}`<br>WEB_AUTHN<br>`"ChallengeName": "WEB_AUTHN", "ChallengeResponses": { "USERNAME": "[username]", "CREDENTIAL": "[AuthenticationResponseJSON]"}`<br>See [AuthenticationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-authenticationresponsejson).<br>PASSWORD<br>`"ChallengeName": "PASSWORD", "ChallengeResponses": { "USERNAME": "[username]", "PASSWORD": "[password]"}`<br>PASSWORD_SRP<br>`"ChallengeName": "PASSWORD_SRP", "ChallengeResponses": { "USERNAME": "[username]", "SRP_A": "[SRP_A]"}`<br>SMS_OTP<br>`"ChallengeName": "SMS_OTP", "ChallengeResponses": {"SMS_OTP_CODE": "[code]", "USERNAME": "[username]"}`<br>EMAIL_OTP<br>`"ChallengeName": "EMAIL_OTP", "ChallengeResponses": {"EMAIL_OTP_CODE": "[code]", "USERNAME": "[username]"}`<br>SMS_MFA<br>`"ChallengeName": "SMS_MFA", "ChallengeResponses": {"SMS_MFA_CODE": "[code]", "USERNAME": "[username]"}`<br>PASSWORD_VERIFIER<br>This challenge response is part of the SRP flow. Amazon Cognito requires that your application respond to this challenge within a few seconds. When the response time exceeds this period, your user pool returns a `NotAuthorizedException` error.<br>`"ChallengeName": "PASSWORD_VERIFIER", "ChallengeResponses": {"PASSWORD_CLAIM_SIGNATURE": "[claim_signature]", "PASSWORD_CLAIM_SECRET_BLOCK": "[secret_block]", "TIMESTAMP": [timestamp], "USERNAME": "[username]"}`<br>CUSTOM_CHALLENGE<br>`"ChallengeName": "CUSTOM_CHALLENGE", "ChallengeResponses": {"USERNAME": "[username]", "ANSWER": "[challenge_answer]"}`<br>NEW_PASSWORD_REQUIRED<br>`"ChallengeName": "NEW_PASSWORD_REQUIRED", "ChallengeResponses": {"NEW_PASSWORD": "[new_password]", "USERNAME": "[username]"}`<br>To set any required attributes that `InitiateAuth` returned in an `requiredAttributes` parameter, add `"userAttributes.[attribute_name]": "[attribute_value]"`. This parameter can also set values for writable attributes that aren't required by your user pool.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>SOFTWARE_TOKEN_MFA<br>`"ChallengeName": "SOFTWARE_TOKEN_MFA", "ChallengeResponses": {"USERNAME": "[username]", "SOFTWARE_TOKEN_MFA_CODE": [authenticator_code]}`<br>DEVICE_SRP_AUTH<br>`"ChallengeName": "DEVICE_SRP_AUTH", "ChallengeResponses": {"USERNAME": "[username]", "DEVICE_KEY": "[device_key]", "SRP_A": "[srp_a]"}`<br>DEVICE_PASSWORD_VERIFIER<br>`"ChallengeName": "DEVICE_PASSWORD_VERIFIER", "ChallengeResponses": {"DEVICE_KEY": "[device_key]", "PASSWORD_CLAIM_SIGNATURE": "[claim_signature]", "PASSWORD_CLAIM_SECRET_BLOCK": "[secret_block]", "TIMESTAMP": [timestamp], "USERNAME": "[username]"}`<br>MFA_SETUP<br>`"ChallengeName": "MFA_SETUP", "ChallengeResponses": {"USERNAME": "[username]"}, "SESSION": "[Session ID from VerifySoftwareToken]"`<br>SELECT_MFA_TYPE<br>`"ChallengeName": "SELECT_MFA_TYPE", "ChallengeResponses": {"USERNAME": "[username]", "ANSWER": "[SMS_MFA\|EMAIL_MFA\|SOFTWARE_TOKEN_MFA]"}`<br>For more information about `SECRET_HASH`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). For information about `DEVICE_KEY`, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `Session` | string | no | length 20..4096; sensitive | The session identifier that maintains the state of authentication requests and challenge responses. If an `AdminInitiateAuth` or `AdminRespondToAuthChallenge` API request results in a determination that your application must pass another challenge, Amazon Cognito returns a session with other challenge parameters. Send this session identifier, unmodified, to the next `AdminRespondToAuthChallenge` request. |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `ContextData` | [ContextDataType](shapes-1.md#contextdatatype) | no |  | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`AdminRespondToAuthChallengeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChallengeName` | [ChallengeNameType](shapes-1.md#challengenametype) |  | The name of the next challenge that you must respond to.<br>Possible challenges include the following:<br>Note:<br>All of the following challenges require `USERNAME` and, when the app client has a client secret, `SECRET_HASH` in the parameters. Include a `DEVICE_KEY` for device authentication.<br>- `WEB_AUTHN`: Respond to the challenge with the results of a successful authentication with a WebAuthn authenticator, or passkey, as `CREDENTIAL`. Examples of WebAuthn authenticators include biometric devices and security keys.<br>- `PASSWORD`: Respond with the user's password as `PASSWORD`.<br>- `PASSWORD_SRP`: Respond with the initial SRP secret as `SRP_A`.<br>- `SELECT_CHALLENGE`: Respond with a challenge selection as `ANSWER`. It must be one of the challenge types in the `AvailableChallenges` response parameter. Add the parameters of the selected challenge, for example `USERNAME` and `SMS_OTP`.<br>- `SMS_MFA`: Respond with the code that your user pool delivered in an SMS message, as `SMS_MFA_CODE`<br>- `EMAIL_MFA`: Respond with the code that your user pool delivered in an email message, as `EMAIL_MFA_CODE`<br>- `EMAIL_OTP`: Respond with the code that your user pool delivered in an email message, as `EMAIL_OTP_CODE` .<br>- `SMS_OTP`: Respond with the code that your user pool delivered in an SMS message, as `SMS_OTP_CODE`.<br>- `PASSWORD_VERIFIER`: Respond with the second stage of SRP secrets as `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP`.<br>- `CUSTOM_CHALLENGE`: This is returned if your custom authentication flow determines that the user should pass another challenge before tokens are issued. The parameters of the challenge are determined by your Lambda function and issued in the `ChallengeParameters` of a challenge response.<br>- `DEVICE_SRP_AUTH`: Respond with the initial parameters of device SRP authentication. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `DEVICE_PASSWORD_VERIFIER`: Respond with `PASSWORD_CLAIM_SIGNATURE`, `PASSWORD_CLAIM_SECRET_BLOCK`, and `TIMESTAMP` after client-side SRP calculations. For more information, see [Signing in with a device](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html#user-pools-remembered-devices-signing-in-with-a-device).<br>- `NEW_PASSWORD_REQUIRED`: For users who are required to change their passwords after successful first login. Respond to this challenge with `NEW_PASSWORD` and any required attributes that Amazon Cognito returned in the `requiredAttributes` parameter. You can also set values for attributes that aren't required by your user pool and that your app client can write.<br>Amazon Cognito only returns this challenge for users who have temporary passwords. When you create passwordless users, you must provide values for all required attributes.<br>Note:<br>In a `NEW_PASSWORD_REQUIRED` challenge response, you can't modify a required attribute that already has a value. In `AdminRespondToAuthChallenge` or `RespondToAuthChallenge`, set a value for any keys that Amazon Cognito returned in the `requiredAttributes` parameter, then use the `AdminUpdateUserAttributes` or `UpdateUserAttributes` API operation to modify the value of any additional attributes.<br>- `MFA_SETUP`: For users who are required to setup an MFA factor before they can sign in. The MFA types activated for the user pool will be listed in the challenge parameters `MFAS_CAN_SETUP` value.<br>To set up time-based one-time password (TOTP) MFA, use the session returned in this challenge from `InitiateAuth` or `AdminInitiateAuth` as an input to `AssociateSoftwareToken`. Then, use the session returned by `VerifySoftwareToken` as an input to `RespondToAuthChallenge` or `AdminRespondToAuthChallenge` with challenge name `MFA_SETUP` to complete sign-in.<br>To set up SMS or email MFA, collect a `phone_number` or `email` attribute for the user. Then restart the authentication flow with an `InitiateAuth` or `AdminInitiateAuth` request. |
| `Session` | string | length 20..4096; sensitive | The session identifier that maintains the state of authentication requests and challenge responses. If an `AdminInitiateAuth` or `AdminRespondToAuthChallenge` API request results in a determination that your application must pass another challenge, Amazon Cognito returns a session with other challenge parameters. Send this session identifier, unmodified, to the next `AdminRespondToAuthChallenge` request. |
| `ChallengeParameters` | map<string, string> |  | The parameters that define your response to the next challenge. |
| `AuthenticationResult` | [AuthenticationResultType](shapes-1.md#authenticationresulttype) |  | The outcome of a successful authentication process. After your application has passed all challenges, Amazon Cognito returns an `AuthenticationResult` with the JSON web tokens (JWTs) that indicate successful sign-in. |
| `AvailableChallenges` | list<[ChallengeNameType](shapes-1.md#challengenametype)> |  | This response parameter lists the available authentication challenges that users can select from in [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice). For example, they might be able to choose between passkey authentication, a one-time password from an SMS message, and a traditional password. |

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`ExpiredCodeException`](shapes-1.md#expiredcodeexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`MFAMethodNotFoundException`](shapes-1.md#mfamethodnotfoundexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordHistoryPolicyViolationException`](shapes-1.md#passwordhistorypolicyviolationexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`SoftwareTokenMFANotFoundException`](shapes-2.md#softwaretokenmfanotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminRevokeUserSession`

- Revokes a specific user session as an administrator. Amazon Cognito revokes all refresh and access tokens that are associated with the session and deletes the session record. You can revoke either a token session or an SSO session, and you can optionally cascade the revocation to linked sessions.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminRevokeUserSession`
- CLI: `aws cognito-idp admin-revoke-user-session`
- boto3: `admin_revoke_user_session` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminRevokeUserSession`

Request (`AdminRevokeUserSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the session. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The username of the user who owns the session. The username must match the user associated with the `SessionId`, to confirm they are the intended target user. |
| `SessionId` | string | yes | length 28..28; pattern `^(tkn\|sso)[a-z0-9]{25}$` | The ID of the session to revoke. This is a 28-character string of lowercase letters and digits, prefixed with `tkn` for a token session or `sso` for an SSO session. |
| `RevokeAssociatedSessions` | [RevokeAssociatedSessionsType](shapes-2.md#revokeassociatedsessionstype) | no |  | Specifies whether to also revoke the sessions that are linked to the targeted session. `NONE`, the default, revokes only the targeted session. `LINKED` also revokes the directly linked session or sessions, interpreted relative to the type of the targeted session: revoking a token session also revokes the parent SSO session it came through, and revoking an SSO session also revokes the token sessions that came through it. The set of linked sessions is eventually consistent, so associated sessions are typically revoked within a few seconds. |

Response (`AdminRevokeUserSessionResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

Example from the model (`smithy.api#examples` of `AdminRevokeUserSession`, lines 4540-4550 of the model file, verbatim): Example revoke a user session as an administrator

```json
          {
            "title": "Example revoke a user session as an administrator",
            "documentation": "The following example revokes a token session for the user testuser and cascades the revocation to the parent SSO session that the token session came through.",
            "input": {
              "UserPoolId": "us-east-1_EXAMPLE",
              "Username": "testuser",
              "SessionId": "tknm5k9p2q7r4s8t1v6w3x0y5z2b",
              "RevokeAssociatedSessions": "LINKED"
            },
            "output": {}
          }
```

### `AdminSetUserMFAPreference`

- Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to authenticate a user if multiple factors are activated. If multiple options are activated and no preference is set, a challenge to choose an MFA option will be returned during sign-in.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminSetUserMFAPreference`
- CLI: `aws cognito-idp admin-set-user-mfa-preference`
- boto3: `admin_set_user_mfa_preference` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminSetUserMFAPreference`

Request (`AdminSetUserMFAPreferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMSMfaSettings` | [SMSMfaSettingsType](shapes-2.md#smsmfasettingstype) | no |  | User preferences for SMS message MFA. Activates or deactivates SMS MFA and sets it as the preferred MFA method when multiple methods are available. |
| `SoftwareTokenMfaSettings` | [SoftwareTokenMfaSettingsType](shapes-2.md#softwaretokenmfasettingstype) | no |  | User preferences for time-based one-time password (TOTP) MFA. Activates or deactivates TOTP MFA and sets it as the preferred MFA method when multiple methods are available. |
| `EmailMfaSettings` | [EmailMfaSettingsType](shapes-1.md#emailmfasettingstype) | no |  | User preferences for email message MFA. Activates or deactivates email MFA and sets it as the preferred MFA method when multiple methods are available. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `WebAuthnMfaSettings` | [WebAuthnMfaSettingsType](shapes-2.md#webauthnmfasettingstype) | no |  | User preferences for passkey MFA. Activates or deactivates passkey MFA for the user. When activated, passkey authentication requires user verification, and passkey sign-in is available when MFA is required. To activate this setting, the `FactorConfiguration` of your user pool `WebAuthnConfiguration` must be `MULTI_FACTOR_WITH_USER_VERIFICATION`. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to set a user's MFA preferences. |

Response (`AdminSetUserMFAPreferenceResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminSetUserPassword`

- Sets the specified user's password in a user pool. This operation administratively sets a temporary or permanent password for a user. With this operation, you can bypass self-service password changes and permit immediate sign-in with the password that you set. To do this, set `Permanent` to `true`.<br>You can also set a new temporary password in this request, send it to a user, and require them to choose a new password on their next sign-in. To do this, set `Permanent` to `false`.<br>If the password is temporary, the user's `Status` becomes `FORCE_CHANGE_PASSWORD`. When the user next tries to sign in, the `InitiateAuth` or `AdminInitiateAuth` response includes the `NEW_PASSWORD_REQUIRED` challenge. If the user doesn't sign in before the temporary password expires, they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them.<br>After the user sets a new password, or if you set a permanent password, their status becomes `Confirmed`.<br>`AdminSetUserPassword` can set a password for the user profile that Amazon Cognito creates for third-party federated users. When you set a password, the federated user's status changes from `EXTERNAL_PROVIDER` to `CONFIRMED`. A user in this state can sign in as a federated user, and initiate authentication flows in the API like a linked native user. They can also modify their password and attributes in token-authenticated API requests like `ChangePassword` and `UpdateUserAttributes`. As a best security practice and to keep users in sync with your external IdP, don't set passwords on federated user profiles. To set up a federated user for native sign-in with a linked native user, refer to [Linking federated users to an existing user profile](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation-consolidate-users.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminSetUserPassword`
- CLI: `aws cognito-idp admin-set-user-password`
- boto3: `admin_set_user_password` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminSetUserPassword`

Request (`AdminSetUserPasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to set the user's password. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `Password` | string | yes | length 0..256; pattern `^[\S]+$`; sensitive | The new temporary or permanent password that you want to set for the user. You can't remove the password for a user who already has a password so that they can only sign in with passwordless methods. In this scenario, you must create a new user without a password. |
| `Permanent` | boolean | no | model default `false` | Set to `true` to set a password that the user can immediately sign in with. Set to `false` to set a temporary password that the user must change on their next sign-in. |

Response (`AdminSetUserPasswordResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordHistoryPolicyViolationException`](shapes-1.md#passwordhistorypolicyviolationexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminSetUserSettings`

- This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token MFA.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminSetUserSettings`
- CLI: `aws cognito-idp admin-set-user-settings`
- boto3: `admin_set_user_settings` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminSetUserSettings`

Request (`AdminSetUserSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the user whose options you're setting. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `MFAOptions` | list<[MFAOptionType](shapes-1.md#mfaoptiontype)> | yes |  | You can use this parameter only to set an SMS configuration that uses SMS for delivery. |

Response (`AdminSetUserSettingsResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminUpdateAuthEventFeedback`

- Provides the feedback for an authentication event generated by threat protection features. Your response indicates that you think that the event either was from a valid user or was an unwanted authentication attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat protection. To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html).<br>To train the threat-protection model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito that a risk rating was assigned at a level you don't agree with.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminUpdateAuthEventFeedback`
- CLI: `aws cognito-idp admin-update-auth-event-feedback`
- boto3: `admin_update_auth_event_feedback` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminUpdateAuthEventFeedback`

Request (`AdminUpdateAuthEventFeedbackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to submit authentication-event feedback. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `EventId` | string | yes | length 1..50; pattern `^[\w+-]+$` | The ID of the threat protection authentication event that you want to update. |
| `FeedbackValue` | [FeedbackValueType](shapes-1.md#feedbackvaluetype) | yes |  | Your feedback to the authentication event. When you provide a `FeedbackValue` value of `valid`, you tell Amazon Cognito that you trust a user session where Amazon Cognito has evaluated some level of risk. When you provide a `FeedbackValue` value of `invalid`, you tell Amazon Cognito that you don't trust a user session, or you don't believe that Amazon Cognito evaluated a high-enough risk level. |

Response (`AdminUpdateAuthEventFeedbackResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception), [`UserPoolAddOnNotEnabledException`](shapes-2.md#userpooladdonnotenabledexception)

### `AdminUpdateDeviceStatus`

- Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a device without deleting it, so you can enable it again later. For more information about device authentication, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminUpdateDeviceStatus`
- CLI: `aws cognito-idp admin-update-device-status`
- boto3: `admin_update_device_status` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminUpdateDeviceStatus`

Request (`AdminUpdateDeviceStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to change a user's device status. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The unique identifier, or device key, of the device that you want to update the status for. |
| `DeviceRememberedStatus` | [DeviceRememberedStatusType](shapes-1.md#devicerememberedstatustype) | no |  | To enable device authentication with the specified device, set to `remembered`.To disable, set to `not_remembered`. |

Response (`AdminUpdateDeviceStatusResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminUpdateUserAttributes`

- Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your API request with a blank value.<br>For custom attributes, you must add a `custom:` prefix to the attribute name, for example `custom:department`.<br>This operation can set a user's email address or phone number as verified and permit immediate sign-in in user pools that require verification of these attributes. To do this, set the `email_verified` or `phone_number_verified` attribute to `true`.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminUpdateUserAttributes`
- CLI: `aws cognito-idp admin-update-user-attributes`
- boto3: `admin_update_user_attributes` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminUpdateUserAttributes`

Request (`AdminUpdateUserAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to update user attributes. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `UserAttributes` | list<[AttributeType](shapes-1.md#attributetype)> | yes |  | An array of name-value pairs representing user attributes.<br>For custom attributes, you must prepend the `custom:` prefix to the attribute name.<br>If your user pool requires verification before Amazon Cognito updates an attribute value that you specify in this request, Amazon Cognito doesn’t immediately update the value of that attribute. After your user receives and responds to a verification message to verify the new value, Amazon Cognito updates the attribute value. Your user can sign in and receive messages with the original attribute value until they verify the new value.<br>To skip the verification message and update the value of an attribute that requires verification in the same API request, include the `email_verified` or `phone_number_verified` attribute, with a value of `true`. If you set the `email_verified` or `phone_number_verified` value for an `email` or `phone_number` attribute that requires verification to `true`, Amazon Cognito doesn’t send a verification message to your user. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`AdminUpdateUserAttributesResponse`):

(no members)

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AdminUserGlobalSignOut`

- Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this operation with your administrative credentials when your user signs out of your app. This results in the following behavior.<br>- Amazon Cognito no longer accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more information, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Amazon Cognito returns an `Access Token has been revoked` error when your app attempts to authorize a user pools API request with a revoked access token that contains the scope `aws.cognito.signin.user.admin`.<br>- Amazon Cognito no longer accepts a signed-out user's ID token in a [GetId](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetId.html) request to an identity pool with `ServerSideTokenCheck` enabled for its user pool IdP configuration in [CognitoIdentityProvider](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_CognitoIdentityProvider.html).<br>- Amazon Cognito no longer accepts a signed-out user's refresh tokens in refresh requests.<br>Other requests might be valid until your user's token expires. This operation doesn't clear the [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) session cookie. To clear the session for a user who signed in with managed login or the classic hosted UI, direct their browser session to the [logout endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AdminUserGlobalSignOut`
- CLI: `aws cognito-idp admin-user-global-sign-out`
- boto3: `admin_user_global_sign_out` (client `cognito-idp`)
- IAM actions: `cognito-idp:AdminUserGlobalSignOut`

Request (`AdminUserGlobalSignOutRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to sign out a user. |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |

Response (`AdminUserGlobalSignOutResponse`):

(no members)

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `AssociateSoftwareToken`

- Begins setup of time-based one-time password (TOTP) multi-factor authentication (MFA) for a user, with a unique private key that Amazon Cognito generates and returns in the API response. You can authorize an `AssociateSoftwareToken` request with either the user's access token, or a session string from a challenge response that you received from Amazon Cognito.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.AssociateSoftwareToken`
- CLI: `aws cognito-idp associate-software-token`
- boto3: `associate_software_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:AssociateSoftwareToken`

Request (`AssociateSoftwareTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`.<br>You can provide either an access token or a session ID in the request. |
| `Session` | string | no | length 20..4096; sensitive | The session identifier that maintains the state of authentication requests and challenge responses. In `AssociateSoftwareToken`, this is the session ID from a successful sign-in. You can provide either an access token or a session ID in the request. |

Response (`AssociateSoftwareTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecretCode` | string | length 16..; pattern `^[A-Za-z0-9]+$`; sensitive | A unique generated shared secret code that is used by the TOTP algorithm to generate a one-time code. |
| `Session` | string | length 20..4096; sensitive | The session identifier that maintains the state of authentication requests and challenge responses. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`SoftwareTokenMFANotFoundException`](shapes-2.md#softwaretokenmfanotfoundexception)

### `CancelPointInTimeRecovery`

- Cancels a point-in-time recovery of a user pool before Amazon Cognito applies any changes. You can cancel a recovery when its status is `PREVIEW_GENERATING` or `PREVIEW_GENERATED`. When you cancel a recovery, Amazon Cognito discards the recovery preview, resumes write operations in the user pool, and sets the status of the recovery to `PREVIEW_CANCELLED`. Your user pool data doesn't change.<br>You can't cancel a recovery after you start it with a request.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CancelPointInTimeRecovery`
- CLI: `aws cognito-idp cancel-point-in-time-recovery`
- boto3: `cancel_point_in_time_recovery` (client `cognito-idp`)
- IAM actions: `cognito-idp:CancelPointInTimeRecovery`

Request (`CancelPointInTimeRecoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the recovery that you want to cancel. |
| `RestoreId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}$` | The ID of the recovery that you want to cancel. Amazon Cognito returns this ID in the response to an `InitiatePointInTimeRecovery` request. |

Response (`CancelPointInTimeRecoveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Restoration` | [RestorationType](shapes-2.md#restorationtype) |  | The details of the canceled recovery, including its status. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ChangePassword`

- Changes the password for the currently signed-in user.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ChangePassword`
- CLI: `aws cognito-idp change-password`
- boto3: `change_password` (client `cognito-idp`)
- IAM actions: `cognito-idp:ChangePassword`

Request (`ChangePasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PreviousPassword` | string | no | length 0..256; pattern `^[\S]+$`; sensitive | The user's previous password. Required if the user has a password. If the user has no password and only signs in with passwordless authentication options, you can omit this parameter. |
| `ProposedPassword` | string | yes | length 0..256; pattern `^[\S]+$`; sensitive | A new password that you prompted the user to enter in your application. |
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the user whose password you want to change. |

Response (`ChangePasswordResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordHistoryPolicyViolationException`](shapes-1.md#passwordhistorypolicyviolationexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `CompleteWebAuthnRegistration`

- Completes registration of a passkey authenticator for the currently signed-in user.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CompleteWebAuthnRegistration`
- CLI: `aws cognito-idp complete-web-authn-registration`
- boto3: `complete_web_authn_registration` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CompleteWebAuthnRegistrationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `Credential` | document | yes |  | A [RegistrationResponseJSON](https://www.w3.org/TR/WebAuthn-3/#dictdef-registrationresponsejson) public-key credential response from the user's passkey provider. |

Response (`CompleteWebAuthnRegistrationResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`WebAuthnChallengeNotFoundException`](shapes-2.md#webauthnchallengenotfoundexception), [`WebAuthnClientMismatchException`](shapes-2.md#webauthnclientmismatchexception), [`WebAuthnCredentialNotSupportedException`](shapes-2.md#webauthncredentialnotsupportedexception), [`WebAuthnNotEnabledException`](shapes-2.md#webauthnnotenabledexception), [`WebAuthnOriginNotAllowedException`](shapes-2.md#webauthnoriginnotallowedexception), [`WebAuthnRelyingPartyMismatchException`](shapes-2.md#webauthnrelyingpartymismatchexception)

### `ConfirmDevice`

- Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option for user pools that perform authentication with the device key of a trusted device in the back end, instead of a user-provided MFA code. For more information about device authentication, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ConfirmDevice`
- CLI: `aws cognito-idp confirm-device`
- boto3: `confirm_device` (client `cognito-idp`)
- IAM actions: `cognito-idp:ConfirmDevice`

Request (`ConfirmDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The unique identifier, or device key, of the device that you want to update the status for. |
| `DeviceSecretVerifierConfig` | [DeviceSecretVerifierConfigType](shapes-1.md#devicesecretverifierconfigtype) | no |  | The configuration of the device secret verifier. |
| `DeviceName` | string | no | length 1..1024 | A friendly name for the device, for example `MyMobilePhone`. |

Response (`ConfirmDeviceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserConfirmationNecessary` | boolean | model default `false` | When `true`, your user must confirm that they want to remember the device. Prompt the user for an answer.<br>When `false`, immediately sets the device as remembered and eligible for device authentication.<br>You can configure your user pool to always remember devices, in which case this response is `false`, or to allow users to opt in, in which case this response is `true`. Configure this option under Device tracking in the Sign-in menu of your user pool. |

Errors: [`DeviceKeyExistsException`](shapes-1.md#devicekeyexistsexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UsernameExistsException`](shapes-2.md#usernameexistsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `ConfirmForgotPassword`

- This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new password for that user.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ConfirmForgotPassword`
- CLI: `aws cognito-idp confirm-forgot-password`
- boto3: `confirm_forgot_password` (client `cognito-idp`)
- IAM actions: `cognito-idp:ConfirmForgotPassword`

Request (`ConfirmForgotPasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client where the user wants to reset their password. This parameter is an identifier of the client application that users are resetting their password from, but this operation resets users' irrespective of the app clients they sign in to. |
| `SecretHash` | string | no | length 1..128; pattern `^[\w+=/]+$`; sensitive | A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and username plus the client ID in the message. For more information about `SecretHash`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `ConfirmationCode` | string | yes | length 1..2048; pattern `^[\S]+$` | The confirmation code that your user pool delivered when your user requested to reset their password. |
| `Password` | string | yes | length 0..256; pattern `^[\S]+$`; sensitive | The new password that your user wants to set. |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`ConfirmForgotPasswordResponse`):

(no members)

Errors: [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`ExpiredCodeException`](shapes-1.md#expiredcodeexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordHistoryPolicyViolationException`](shapes-1.md#passwordhistorypolicyviolationexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyFailedAttemptsException`](shapes-2.md#toomanyfailedattemptsexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `ConfirmSignUp`

- Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your user when they signed up in your user pool. After your user enters their code, they confirm ownership of the email address or phone number that they provided, and their user account becomes active. Depending on your user pool configuration, your users will receive their confirmation code in an email or SMS message.<br>Local users who signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate through an external identity provider (IdP) have already been confirmed by their IdP.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ConfirmSignUp`
- CLI: `aws cognito-idp confirm-sign-up`
- boto3: `confirm_sign_up` (client `cognito-idp`)
- IAM actions: `cognito-idp:ConfirmSignUp`

Request (`ConfirmSignUpRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client associated with the user pool. |
| `SecretHash` | string | no | length 1..128; pattern `^[\w+=/]+$`; sensitive | A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and username plus the client ID in the message. For more information about `SecretHash`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `ConfirmationCode` | string | yes | length 1..2048; pattern `^[\S]+$` | The confirmation code that your user pool sent in response to the `SignUp` request. |
| `ForceAliasCreation` | boolean | no | model default `false` | When `true`, forces user confirmation despite any existing aliases. Defaults to `false`. A value of `true` migrates the alias from an existing user to the new user if an existing user already has the phone number or email address as an alias.<br>Say, for example, that an existing user has an `email` attribute of `bob@example.com` and email is an alias in your user pool. If the new user also has an email of `bob@example.com` and your `ConfirmSignUp` response sets `ForceAliasCreation` to `true`, the new user can sign in with a username of `bob@example.com` and the existing user can no longer do so.<br>If `false` and an attribute belongs to an existing alias, this request returns an AliasExistsException error.<br>For more information about sign-in aliases, see [Customizing sign-in attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-aliases). |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |
| `Session` | string | no | length 20..4096; sensitive | The optional session ID from a `SignUp` API request. You can sign in a user directly from the sign-up process with the `USER_AUTH` authentication flow. |

Response (`ConfirmSignUpResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Session` | string | length 20..4096; sensitive | A session identifier that you can use to immediately sign in the confirmed user. You can automatically sign users in with the one-time password that they provided in a successful `ConfirmSignUp` request. |

Errors: [`AliasExistsException`](shapes-1.md#aliasexistsexception), [`CodeMismatchException`](shapes-1.md#codemismatchexception), [`ExpiredCodeException`](shapes-1.md#expiredcodeexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyFailedAttemptsException`](shapes-2.md#toomanyfailedattemptsexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `CreateCIMDPolicy`

- Creates a Client ID Metadata Document (CIMD) policy for an app client. With a CIMD policy, OAuth clients can identify themselves to your user pool with an HTTPS URL as their client ID. Amazon Cognito retrieves the client metadata document from that URL and accepts the client only when the URL matches one of the URL patterns in the policy.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateCIMDPolicy`
- CLI: `aws cognito-idp create-cimd-policy`
- boto3: `create_cimd_policy` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateCIMDPolicy`

Request (`CreateCIMDPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create the CIMD policy. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to associate with the CIMD policy. |
| `PolicyName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | A friendly name for the CIMD policy. |
| `CacheDuration` | integer | no | range 86400..31556952 | The length of time, in seconds, that Amazon Cognito caches a client metadata document when the document's `Cache-Control` header doesn't set a `max-age` between one day and one year. When the header sets a `max-age` in that range, Amazon Cognito uses the header value instead. The value must be between 86,400 seconds (one day) and 31,556,952 seconds (one year). If you don't set a value, the default is 86,400 seconds. |
| `URLPatterns` | list<string> | yes | length 1..5 | One to five HTTPS URL patterns. Amazon Cognito accepts a client ID metadata document URL only when it matches one of these patterns. Each pattern can contain at most one `*` wildcard, which must replace a whole domain label or path segment. For example, `https://*.example.com/client.json` or `https://client.example.com/cimd/*`. |

Response (`CreateCIMDPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CIMDPolicy` | [CIMDPolicyType](shapes-1.md#cimdpolicytype) |  | The CIMD policy that you created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateGroup`

- Creates a new group in the specified user pool. For more information about user pool groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateGroup`
- CLI: `aws cognito-idp create-group`
- boto3: `create_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateGroup`, `iam:PassRole`

Request (`CreateGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | A name for the group. This name must be unique in your user pool. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create a user group. |
| `Description` | string | no | length 0..2048 | A description of the group that you're creating. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | The Amazon Resource Name (ARN) for the IAM role that you want to associate with the group. A group role primarily declares a preferred role for the credentials that you get from an identity pool. Amazon Cognito ID tokens have a `cognito:preferred_role` claim that presents the highest-precedence group that a user belongs to. Both ID and access tokens also contain a `cognito:groups` claim that list all the groups that a user is a member of. |
| `Precedence` | integer | no | range 0.. | A non-negative integer value that specifies the precedence of this group relative to the other groups that a user can belong to in the user pool. Zero is the highest precedence value. Groups with lower `Precedence` values take precedence over groups with higher or null `Precedence` values. If a user belongs to two or more groups, it is the group with the lowest precedence value whose role ARN is given in the user's tokens for the `cognito:roles` and `cognito:preferred_role` claims.<br>Two groups can have the same `Precedence` value. If this happens, neither group takes precedence over the other. If two groups with the same `Precedence` have the same role ARN, that role is used in the `cognito:preferred_role` claim in tokens for users in each group. If the two groups have different role ARNs, the `cognito:preferred_role` claim isn't set in users' tokens.<br>The default `Precedence` value is null. The maximum `Precedence` value is `2^31-1`. |

Response (`CreateGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Group` | [GroupType](shapes-1.md#grouptype) |  | The response object for a created group. |

Errors: [`GroupExistsException`](shapes-1.md#groupexistsexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateIdentityProvider`

- Adds a configuration and trust relationship between a third-party identity provider (IdP) and a user pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party libraries. For more information, see [Third-party IdP sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateIdentityProvider`
- CLI: `aws cognito-idp create-identity-provider`
- boto3: `create_identity_provider` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateIdentityProvider`

Request (`CreateIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The Id of the user pool where you want to create an IdP. |
| `ProviderName` | string | yes | length 1..32; pattern `^[^_\p{Z}][\p{L}\p{M}\p{S}\p{N}\p{P}][^_\p{Z}]+$` | The name that you want to assign to the IdP. You can pass the identity provider name in the `identity_provider` query parameter of requests to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) to silently redirect to sign-in with the associated IdP. |
| `ProviderType` | [IdentityProviderTypeType](shapes-1.md#identityprovidertypetype) | yes |  | The type of IdP that you want to add. Amazon Cognito supports OIDC, SAML 2.0, Login With Amazon, Sign In With Apple, Google, and Facebook IdPs. |
| `ProviderDetails` | map<string, string> | yes |  | The scopes, URLs, and identifiers for your external identity provider. The following examples describe the provider detail keys for each IdP type. These values and their schema are subject to change. Social IdP `authorize_scopes` values must match the values listed here.<br>OpenID Connect (OIDC)<br>Amazon Cognito accepts the following elements when it can't discover endpoint URLs from `oidc_issuer`: `attributes_url`, `authorize_url`, `jwks_uri`, `token_url`.<br>Create or update request: `"ProviderDetails": { "attributes_request_method": "GET", "attributes_url": "https://auth.example.com/userInfo", "authorize_scopes": "openid profile email", "authorize_url": "https://auth.example.com/authorize", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "jwks_uri": "https://auth.example.com/.well-known/jwks.json", "oidc_issuer": "https://auth.example.com", "token_url": "https://example.com/token" }`<br>Describe response: `"ProviderDetails": { "attributes_request_method": "GET", "attributes_url": "https://auth.example.com/userInfo", "attributes_url_add_attributes": "false", "authorize_scopes": "openid profile email", "authorize_url": "https://auth.example.com/authorize", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "jwks_uri": "https://auth.example.com/.well-known/jwks.json", "oidc_issuer": "https://auth.example.com", "token_url": "https://example.com/token" }`<br>SAML<br>Create or update request with Metadata URL: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "MetadataURL": "https://auth.example.com/sso/saml/metadata", "RequestSigningAlgorithm": "rsa-sha256" }`<br>Create or update request with Metadata file: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "MetadataFile": "[metadata XML]", "RequestSigningAlgorithm": "rsa-sha256" }`<br>The value of `MetadataFile` must be the plaintext metadata document with all quote (") characters escaped by backslashes.<br>Describe response: `"ProviderDetails": { "IDPInit": "true", "IDPSignout": "true", "EncryptedResponses" : "true", "ActiveEncryptionCertificate": "[certificate]", "MetadataURL": "https://auth.example.com/sso/saml/metadata", "RequestSigningAlgorithm": "rsa-sha256", "SLORedirectBindingURI": "https://auth.example.com/slo/saml", "SSORedirectBindingURI": "https://auth.example.com/sso/saml" }`<br>LoginWithAmazon<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "profile postal_code", "client_id": "amzn1.application-oa2-client.1example23456789", "client_secret": "provider-app-client-secret"`<br>Describe response: `"ProviderDetails": { "attributes_url": "https://api.amazon.com/user/profile", "attributes_url_add_attributes": "false", "authorize_scopes": "profile postal_code", "authorize_url": "https://www.amazon.com/ap/oa", "client_id": "amzn1.application-oa2-client.1example23456789", "client_secret": "provider-app-client-secret", "token_request_method": "POST", "token_url": "https://api.amazon.com/auth/o2/token" }`<br>Google<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "email profile openid", "client_id": "1example23456789.apps.googleusercontent.com", "client_secret": "provider-app-client-secret" }`<br>Describe response: `"ProviderDetails": { "attributes_url": "https://people.googleapis.com/v1/people/me?personFields=", "attributes_url_add_attributes": "true", "authorize_scopes": "email profile openid", "authorize_url": "https://accounts.google.com/o/oauth2/v2/auth", "client_id": "1example23456789.apps.googleusercontent.com", "client_secret": "provider-app-client-secret", "oidc_issuer": "https://accounts.google.com", "token_request_method": "POST", "token_url": "https://www.googleapis.com/oauth2/v4/token" }`<br>SignInWithApple<br>Create or update request: `"ProviderDetails": { "authorize_scopes": "email name", "client_id": "com.example.cognito", "private_key": "1EXAMPLE", "key_id": "2EXAMPLE", "team_id": "3EXAMPLE" }`<br>Describe response: `"ProviderDetails": { "attributes_url_add_attributes": "false", "authorize_scopes": "email name", "authorize_url": "https://appleid.apple.com/auth/authorize", "client_id": "com.example.cognito", "key_id": "1EXAMPLE", "oidc_issuer": "https://appleid.apple.com", "team_id": "2EXAMPLE", "token_request_method": "POST", "token_url": "https://appleid.apple.com/auth/token" }`<br>Facebook<br>Create or update request: `"ProviderDetails": { "api_version": "v17.0", "authorize_scopes": "public_profile, email", "client_id": "1example23456789", "client_secret": "provider-app-client-secret" }`<br>Describe response: `"ProviderDetails": { "api_version": "v17.0", "attributes_url": "https://graph.facebook.com/v17.0/me?fields=", "attributes_url_add_attributes": "true", "authorize_scopes": "public_profile, email", "authorize_url": "https://www.facebook.com/v17.0/dialog/oauth", "client_id": "1example23456789", "client_secret": "provider-app-client-secret", "token_request_method": "GET", "token_url": "https://graph.facebook.com/v17.0/oauth/access_token" }` |
| `AttributeMapping` | map<string, string> | no |  | A mapping of IdP attributes to standard and custom user pool attributes. Specify a user pool attribute as the key of the key-value pair, and the IdP attribute claim name as the value. |
| `IdpIdentifiers` | list<string> | no | length 0..50 | An array of IdP identifiers, for example `"IdPIdentifiers": [ "MyIdP", "MyIdP2" ]`. Identifiers are friendly names that you can pass in the `idp_identifier` query parameter of requests to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html) to silently redirect to sign-in with the associated IdP. Identifiers in a domain format also enable the use of [email-address matching with SAML providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managing-saml-idp-naming.html). |
| `AcrMapping` | map<string, string> | no | length 0..4 | A mapping between the authentication context class reference (ACR) levels of your user pool and the ACR values of the external OpenID Connect (OIDC) identity provider (IdP). The map is keyed by level, from `Level1` through `Level4`, and each value is the ACR value that the IdP uses for the corresponding level. Amazon Cognito uses this mapping to translate a requested user pool ACR level to the value that the IdP expects, and to map an ACR value that the IdP returns back to a user pool level. When the IdP returns an ACR value that isn't mapped, Amazon Cognito resolves it to the lowest level. Only OIDC IdPs support ACR mapping.<br>Setting `AcrMapping` is available in all feature plans. It isn't restricted to the Essentials or Plus feature plan. |

Response (`CreateIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityProvider` | [IdentityProviderType](shapes-1.md#identityprovidertype) |  | The details of the new user pool IdP. |

Errors: [`DuplicateProviderException`](shapes-1.md#duplicateproviderexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateManagedLoginBranding`

- Creates a new set of branding settings for a user pool style in Amazon Cognito. This operation programmatically creates a new style in the branding editor.<br>To assign the new style to an app client immediately, provide a `ClientId`. To create a style that you want to assign to app clients later, omit `ClientId` and then assign the style with .<br>Provides values for UI customization in a `Settings` JSON object and image files in an `Assets` array. To send the JSON object `Document` type parameter in `Settings`, you might need to update to the most recent version of your Amazon Web Services SDK. To create a new style with default settings, set `UseCognitoProvidedValues` to `true` and don't provide values for any other options.<br>This operation has a 2-megabyte request-size limit and include the CSS settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that you pass all parameters in one request and preserves existing style settings that you don't specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateManagedLoginBranding`
- CLI: `aws cognito-idp create-managed-login-branding`
- boto3: `create_managed_login_branding` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateManagedLoginBranding`

Request (`CreateManagedLoginBrandingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create a new branding style. |
| `ClientId` | string | no | length 0..128; pattern `^[\w+-]*$`; model default `""` | The app client that you want to display the new branding style. Must be an app client in the requested user pool.<br>When you omit this parameter, Amazon Cognito creates the style without an app client. Assign it to app clients later with . |
| `ManagedLoginBrandingName` | string | no | length 1..128; pattern `^[\w\s+=,.@-]+$` | A friendly name that identifies the new branding style in responses and in the branding editor. When you reuse a style across app clients, a name tells you what the style is for. |
| `UseCognitoProvidedValues` | boolean | no | model default `false` | When true, applies the default branding style options. These default options are managed by Amazon Cognito. You can modify them later in the branding editor.<br>When you specify `true` for this option, you must also omit values for `Settings` and `Assets` in the request. |
| `Settings` | document | no |  | A JSON file, encoded as a `Document` type, with the the settings that you want to apply to your style.<br>The following components are not currently implemented and reserved for future use:<br>- `signUp`<br>- `instructions`<br>- `sessionTimerDisplay`<br>- `languageSelector` (for localization, see [Managed login localization)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization) |
| `Assets` | list<[AssetType](shapes-1.md#assettype)> | no | length 0..40 | An array of image files that you want to apply to functions like backgrounds, logos, and icons. Each object must also indicate whether it is for dark mode, light mode, or browser-adaptive mode. |

Response (`CreateManagedLoginBrandingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBranding` | [ManagedLoginBrandingType](shapes-1.md#managedloginbrandingtype) |  | The details of the branding style that you created. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ManagedLoginBrandingExistsException`](shapes-1.md#managedloginbrandingexistsexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateResourceServer`

- Creates a new OAuth2.0 resource server and defines custom scopes within it. Resource servers are associated with custom scopes and machine-to-machine (M2M) authorization. For more information, see [Access control with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateResourceServer`
- CLI: `aws cognito-idp create-resource-server`
- boto3: `create_resource_server` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateResourceServer`

Request (`CreateResourceServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create a resource server. |
| `Identifier` | string | yes | length 1..256; pattern `^[\x21\x23-\x5B\x5D-\x7E]+$` | A unique resource server identifier for the resource server. The identifier can be an API friendly name like `solar-system-data`. You can also set an API URL like `https://solar-system-data-api.example.com` as your identifier.<br>Amazon Cognito represents scopes in the access token in the format `$resource-server-identifier/$scope`. Longer scope-identifier strings increase the size of your access tokens. |
| `Name` | string | yes | length 1..256; pattern `^[\w\s+=,.@-]+$` | A friendly name for the resource server. |
| `Scopes` | list<[ResourceServerScopeType](shapes-2.md#resourceserverscopetype)> | no | length 0..100 | A list of custom scopes. Each scope is a key-value map with the keys `ScopeName` and `ScopeDescription`. The name of a custom scope is a combination of `ScopeName` and the resource server `Name` in this request, for example `MyResourceServerName/MyScopeName`. |

Response (`CreateResourceServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceServer` | [ResourceServerType](shapes-2.md#resourceservertype) |  | The details of the new resource server. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateTerms`

- Creates terms documents in an Amazon Cognito user pool. When Terms and conditions and Privacy policy documents are configured, an app client that is assigned them displays links to them in the sign-up page of managed login for the app client.<br>To assign the new terms documents to an app client immediately, provide a `ClientId`. To create terms documents that you want to assign to app clients later, omit `ClientId` and then assign them with .<br>You can provide URLs for terms documents in the languages that are supported by [managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization). Amazon Cognito directs users to the terms documents for their current language, with fallback to `default` if no document exists for the language.<br>Each request accepts one type of terms document and a map of language-to-link for that document type. You must provide both types of terms documents in at least one language before Amazon Cognito displays your terms documents. Supply each type in separate requests.<br>For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateTerms`
- CLI: `aws cognito-idp create-terms`
- boto3: `create_terms` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateTerms`

Request (`CreateTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create terms documents. |
| `ClientId` | string | no | length 0..128; pattern `^[\w+-]*$`; model default `""` | The ID of the app client that you want to display the new terms documents. Must be an app client in the requested user pool.<br>When you omit this parameter, Amazon Cognito creates the terms documents without an app client. Assign them to app clients later with . |
| `TermsName` | string | yes | pattern `^(terms-of-use\|privacy-policy)$` | A friendly name for the document that you want to create in the current request. Must begin with `terms-of-use` or `privacy-policy` as identification of the document type. Provide URLs for both `terms-of-use` and `privacy-policy` in separate requests. |
| `TermsSource` | [TermsSourceType](shapes-2.md#termssourcetype) | yes |  | This parameter is reserved for future use and currently accepts only one value. |
| `Enforcement` | [TermsEnforcementType](shapes-2.md#termsenforcementtype) | yes |  | This parameter is reserved for future use and currently accepts only one value. |
| `Links` | map<string, string> | no | length 1..13 | A map of URLs to languages. For each localized language that will view the requested `TermsName`, assign a URL. A selection of `cognito:default` displays for all languages that don't have a language-specific URL.<br>For example, `"cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"`. |

Response (`CreateTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Terms` | [TermsType](shapes-2.md#termstype) |  | A summary of your terms documents. Includes a unique identifier for later changes to the terms documents. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TermsExistsException`](shapes-2.md#termsexistsexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateUserImportJob`

- Creates a user import job. You can import users into user pools from a comma-separated values (CSV) file without adding Amazon Cognito MAU costs to your Amazon Web Services bill.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateUserImportJob`
- CLI: `aws cognito-idp create-user-import-job`
- boto3: `create_user_import_job` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateUserImportJob`, `iam:PassRole`

Request (`CreateUserImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..128; pattern `^[\w\s+=,.@-]+$` | A friendly name for the user import job. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to import users into. |
| `CloudWatchLogsRoleArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:[\w+=/,.@-]+:([\w+=/,.@-]*)?:[0-9]+:[\w+=/,.@-]+(:[\w+=/,.@-]+)?(:[\w+=/,.@-]+)?$` | You must specify an IAM role that has permission to log import-job results to Amazon CloudWatch Logs. This parameter is the ARN of that role. |
| `PasswordHashingAlgorithm` | [PasswordHashingAlgorithmType](shapes-1.md#passwordhashingalgorithmtype) | no |  | The password hashing algorithm used to generate the hashes in the CSV file for this import job.<br>Valid values: `BCRYPT` \| `SCRYPT` \| `ARGON2ID` \| `PBKDF2_SHA256` |

Response (`CreateUserImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserImportJob` | [UserImportJobType](shapes-2.md#userimportjobtype) |  | The details of the user import job. Includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PreconditionNotMetException`](shapes-2.md#preconditionnotmetexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `AdminSetUserSettings` says "This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token MFA.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/cognito-idp/2016-04-18/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `CreateManagedLoginBranding` says "assign the style with ."; the Amazon Cognito user pools API Reference (CreateManagedLoginBranding) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html, retrieved 2026-12-26) states "To create a style that you want to assign to app clients later, omit `ClientId` and then assign the style with AssociateManagedLoginBranding."; the model text drops the operation name there; the API Reference page of this operation names `AssociateManagedLoginBranding`. The table keeps the model text.
- Source inconsistency: the model documentation of `CreateTerms` says "assign them with ."; the Amazon Cognito user pools API Reference (CreateTerms) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateTerms.html, retrieved 2026-12-26) states "To create terms documents that you want to assign to app clients later, omit `ClientId` and then assign them with AssociateTerms."; the model text drops the operation name there; the API Reference page of this operation names `AssociateTerms`. The table keeps the model text.
- Source inconsistency: the model documentation of `CreateManagedLoginBrandingRequest.ClientId` says "Assign it to app clients later with ."; the Amazon Cognito user pools API Reference (CreateManagedLoginBranding) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html, retrieved 2026-12-26) states "Assign it to app clients later with AssociateManagedLoginBranding."; the model text drops the operation name there; the API Reference page of this operation names `AssociateManagedLoginBranding`. The table keeps the model text.
- Source inconsistency: the model documentation of `CreateTermsRequest.ClientId` says "Assign them to app clients later with ."; the Amazon Cognito user pools API Reference (CreateTerms) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateTerms.html, retrieved 2026-12-26) states "Assign them to app clients later with AssociateTerms."; the model text drops the operation name there; the API Reference page of this operation names `AssociateTerms`. The table keeps the model text.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
