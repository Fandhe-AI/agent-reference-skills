---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider operations (cognito-identity-provider) (part 2/4)

## Signature / Usage

Operations of `cognito-identity-provider` (sdkId `Cognito Identity Provider`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateUserPool`

- Creates a new Amazon Cognito user pool. This operation sets basic and advanced configuration options.<br>Important:<br>If you don't provide a value for an attribute, Amazon Cognito sets it to its default value.<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateUserPool`
- CLI: `aws cognito-idp create-user-pool`
- boto3: `create_user_pool` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateUserPool`, `cognito-idp:TagResource`, `iam:PassRole`

Request (`CreateUserPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolName` | string | yes | length 1..128; pattern `^[\w\s+=,.@-]+$` | A friendly name for your user pool. |
| `Policies` | [UserPoolPolicyType](shapes-2.md#userpoolpolicytype) | no |  | The password policy and sign-in policy in the user pool. The password policy sets options like password complexity requirements and password history. The sign-in policy sets the options available to applications in [choice-based authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice). |
| `DeletionProtection` | [DeletionProtectionType](shapes-1.md#deletionprotectiontype) | no |  | When active, `DeletionProtection` prevents accidental deletion of your user pool. Before you can delete a user pool that you have protected against deletion, you must deactivate this feature.<br>When you try to delete a protected user pool in a `DeleteUserPool` API request, Amazon Cognito returns an `InvalidParameterException` error. To delete a protected user pool, send a new `DeleteUserPool` request after you deactivate deletion protection in an `UpdateUserPool` API request. |
| `LambdaConfig` | [LambdaConfigType](shapes-1.md#lambdaconfigtype) | no |  | A collection of user pool Lambda triggers. Amazon Cognito invokes triggers at several possible stages of authentication operations. Triggers can modify the outcome of the operations that invoked them. |
| `AutoVerifiedAttributes` | list<[VerifiedAttributeType](shapes-2.md#verifiedattributetype)> | no |  | The attributes that you want your user pool to automatically verify. For more information, see [Verifying contact information at sign-up](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#allowing-users-to-sign-up-and-confirm-themselves). |
| `AliasAttributes` | list<[AliasAttributeType](shapes-1.md#aliasattributetype)> | no |  | Attributes supported as an alias for this user pool. For more information about alias attributes, see [Customizing sign-in attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-aliases). |
| `UsernameAttributes` | list<[UsernameAttributeType](shapes-2.md#usernameattributetype)> | no |  | Specifies whether a user can use an email address or phone number as a username when they sign up. For more information, see [Customizing sign-in attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-aliases). |
| `SmsVerificationMessage` | string | no | length 6..140; pattern `\{####\}` | This parameter is no longer used. |
| `EmailVerificationMessage` | string | no | length 6..20000; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*\{####\}[\p{L}\p{M}\p{S}\p{N}\p{P}\s*]*$` | This parameter is no longer used. |
| `EmailVerificationSubject` | string | no | length 1..140; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\s]+$` | This parameter is no longer used. |
| `VerificationMessageTemplate` | [VerificationMessageTemplateType](shapes-2.md#verificationmessagetemplatetype) | no |  | The template for the verification message that your user pool delivers to users who set an email address or phone number attribute.<br>Set the email message type that corresponds to your `DefaultEmailOption` selection. For `CONFIRM_WITH_LINK`, specify an `EmailMessageByLink` and leave `EmailMessage` blank. For `CONFIRM_WITH_CODE`, specify an `EmailMessage` and leave `EmailMessageByLink` blank. When you supply both parameters with either choice, Amazon Cognito returns an error. |
| `SmsAuthenticationMessage` | string | no | length 6..140; pattern `\{####\}` | The contents of the SMS message that your user pool sends to users in SMS OTP and MFA authentication. |
| `MfaConfiguration` | [UserPoolMfaType](shapes-2.md#userpoolmfatype) | no |  | Sets multi-factor authentication (MFA) to be on, off, or optional. When `ON`, all users must set up MFA before they can sign in. When `OPTIONAL`, your application must make a client-side determination of whether a user wants to register an MFA device. For user pools with adaptive authentication with threat protection, choose `OPTIONAL`.<br>When `MfaConfiguration` is `OPTIONAL`, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA factor.<br>The `CreateUserPool` operation supports only SMS MFA configuration. If you set `MfaConfiguration` to either of these values, include an `SmsConfiguration` in the same request:<br>- `ON` – Requires MFA for all users<br>- `OPTIONAL` – Makes MFA optional for each user<br>If you omit `SmsConfiguration`, the operation returns an `InvalidParameterException`. To configure TOTP or email MFA, use the [SetUserPoolMfaConfig](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetUserPoolMfaConfig.html) operation. You can also use `SetUserPoolMfaConfig` to add MFA factors later. |
| `UserAttributeUpdateSettings` | [UserAttributeUpdateSettingsType](shapes-2.md#userattributeupdatesettingstype) | no |  | The settings for updates to user attributes. These settings include the property `AttributesRequireVerificationBeforeUpdate`, a user-pool setting that tells Amazon Cognito how to handle changes to the value of your users' email address and phone number attributes. For more information, see [Verifying updates to email addresses and phone numbers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-email-phone-verification.html#user-pool-settings-verifications-verify-attribute-updates). |
| `DeviceConfiguration` | [DeviceConfigurationType](shapes-1.md#deviceconfigurationtype) | no |  | The device-remembering configuration for a user pool. Device remembering or device tracking is a "Remember me on this device" option for user pools that perform authentication with the device key of a trusted device in the back end, instead of a user-provided MFA code. For more information about device authentication, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). A null value indicates that you have deactivated device remembering in your user pool.<br>Note:<br>When you provide a value for any `DeviceConfiguration` field, you activate the Amazon Cognito device-remembering feature. For more information, see [Working with devices](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html). |
| `EmailConfiguration` | [EmailConfigurationType](shapes-1.md#emailconfigurationtype) | no |  | The email configuration of your user pool. The email configuration type sets your preferred sending method, Amazon Web Services Region, and sender for messages from your user pool. |
| `SmsConfiguration` | [SmsConfigurationType](shapes-2.md#smsconfigurationtype) | no |  | The settings for your Amazon Cognito user pool to send SMS messages with Amazon Simple Notification Service. To send SMS messages with Amazon SNS in the Amazon Web Services Region that you want, the Amazon Cognito user pool uses an Identity and Access Management (IAM) role in your Amazon Web Services account. For more information see [SMS message settings](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html). |
| `UserPoolTags` | map<string, string> | no |  | The tag keys and values to assign to the user pool. A tag is a label that you can use to categorize and manage user pools in different ways, such as by purpose, owner, environment, or other criteria. |
| `AdminCreateUserConfig` | [AdminCreateUserConfigType](shapes-1.md#admincreateuserconfigtype) | no |  | The configuration for administrative creation of users. Includes the template for the invitation message for new users, the duration of temporary passwords, and permitting self-service sign-up. |
| `Schema` | list<[SchemaAttributeType](shapes-2.md#schemaattributetype)> | no | length 1..50 | An array of attributes for the new user pool. You can add custom attributes and modify the properties of default attributes. The specifications in this parameter set the required attributes in your user pool. For more information, see [Working with user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html). |
| `UserPoolAddOns` | [UserPoolAddOnsType](shapes-2.md#userpooladdonstype) | no |  | Contains settings for activation of threat protection, including the operating mode and additional authentication types. To log user security information but take no action, set to `AUDIT`. To configure automatic security responses to potentially unwanted traffic to your user pool, set to `ENFORCED`.<br>For more information, see [Adding advanced security to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-advanced-security.html). To activate this setting, your user pool must be on the [Plus tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-plus.html). |
| `DcrConfiguration` | [DcrConfigurationType](shapes-1.md#dcrconfigurationtype) | no |  | The dynamic client registration configuration for the user pool. With dynamic client registration, applications can register their own app clients at runtime through the registration endpoint of your user pool domain. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |
| `UsernameConfiguration` | [UsernameConfigurationType](shapes-2.md#usernameconfigurationtype) | no |  | Sets the case sensitivity option for sign-in usernames. When `CaseSensitive` is `false` (case insensitive), users can sign in with any combination of capital and lowercase letters. For example, `username`, `USERNAME`, or `UserName`, or for email, `email@example.com` or `EMaiL@eXamplE.Com`. For most use cases, set case sensitivity to `false` as a best practice. When usernames and email addresses are case insensitive, Amazon Cognito treats any variation in case as the same user, and prevents a case variation from being assigned to the same attribute for a different user.<br>When `CaseSensitive` is `true` (case sensitive), Amazon Cognito interprets `USERNAME` and `UserName` as distinct users.<br>This configuration is immutable after you set it. |
| `AccountRecoverySetting` | [AccountRecoverySettingType](shapes-1.md#accountrecoverysettingtype) | no |  | The available verified method a user can use to recover their password when they call `ForgotPassword`. You can use this setting to define a preferred method when a user has more than one method available. With this setting, SMS doesn't qualify for a valid password recovery mechanism if the user also has SMS multi-factor authentication (MFA) activated. Email MFA is also disqualifying for account recovery with email. In the absence of this setting, Amazon Cognito uses the legacy behavior to determine the recovery method where SMS is preferred over email.<br>As a best practice, configure both `verified_email` and `verified_phone_number`, with one having a higher priority than the other. |
| `UserPoolTier` | [UserPoolTierType](shapes-2.md#userpooltiertype) | no |  | The user pool [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html), or tier. This parameter determines the eligibility of the user pool for features like managed login, access-token customization, and threat protection. Defaults to `ESSENTIALS`. |
| `KeyConfiguration` | [KeyConfigurationType](shapes-1.md#keyconfigurationtype) | no |  | The key configuration for the user pool. Specifies the key type and KMS key ARN for encryption. |
| `IssuerConfiguration` | [IssuerConfigurationType](shapes-1.md#issuerconfigurationtype) | no |  | The issuer configuration for the user pool. Specifies the issuer type for token generation. |
| `AcrConfiguration` | map<string, [AcrLevelConfigType](shapes-1.md#acrlevelconfigtype)> | no | length 0..4 | The custom names for the authentication context class reference (ACR) levels in your user pool. Amazon Cognito defines four fixed ACR levels that represent increasing authentication assurance. The combination of authentication factors that satisfies each level is fixed and you can't change it. With this configuration, you customize only the URI name that Amazon Cognito reports for each level in the `acr` token claim.<br>You can override a subset of the levels. By default, the levels are named `urn:cognito:loa:1` through `urn:cognito:loa:4`, and Amazon Cognito applies the default name to any level that you don't specify. Each name must be unique across all four levels, including any default names that apply to levels you don't override. A name can contain any character that is valid in a URL or a URN.<br>Configuring custom ACR level names requires the Essentials or Plus feature plan. To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher. |

Response (`CreateUserPoolResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPool` | [UserPoolType](shapes-2.md#userpooltype) |  | The details of the created user pool. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`TierChangeNotAllowedException`](shapes-2.md#tierchangenotallowedexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserPoolTaggingException`](shapes-2.md#userpooltaggingexception)

Example from the model (`smithy.api#examples` of `CreateUserPool`, lines 8342-8799 of the model file, verbatim): Example user pool with email and username sign-in

```json
          {
            "title": "Example user pool with email and username sign-in",
            "documentation": "The following example creates a user pool with all configurable properties set to an example value. The resulting user pool allows sign-in with username or email address, has optional MFA, and has a Lambda function assigned to each possible trigger.",
            "input": {
              "AccountRecoverySetting": {
                "RecoveryMechanisms": [
                  {
                    "Name": "verified_email",
                    "Priority": 1
                  }
                ]
              },
              "AdminCreateUserConfig": {
                "AllowAdminCreateUserOnly": false,
                "InviteMessageTemplate": {
                  "EmailMessage": "Your username is {username} and temporary password is {####}.",
                  "EmailSubject": "Your sign-in information",
                  "SMSMessage": "Your username is {username} and temporary password is {####}."
                }
              },
              "AliasAttributes": [
                "email"
              ],
              "AutoVerifiedAttributes": [
                "email"
              ],
              "DeviceConfiguration": {
                "ChallengeRequiredOnNewDevice": true,
                "DeviceOnlyRememberedOnUserPrompt": true
              },
              "DeletionProtection": "ACTIVE",
              "EmailConfiguration": {
                "ConfigurationSet": "my-test-ses-configuration-set",
                "EmailSendingAccount": "DEVELOPER",
                "From": "support@example.com",
                "ReplyToEmailAddress": "support@example.com",
                "SourceArn": "arn:aws:ses:us-east-1:123456789012:identity/support@example.com"
              },
              "EmailVerificationMessage": "Your verification code is {####}.",
              "EmailVerificationSubject": "Verify your email address",
              "LambdaConfig": {
                "KMSKeyID": "arn:aws:kms:us-east-1:123456789012:key/a6c4f8e2-0c45-47db-925f-87854bc9e357",
                "CustomEmailSender": {
                  "LambdaArn": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "LambdaVersion": "V1_0"
                },
                "CustomSMSSender": {
                  "LambdaArn": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "LambdaVersion": "V1_0"
                },
                "CustomMessage": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "DefineAuthChallenge": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "InboundFederation": {
                  "LambdaArn": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "LambdaVersion": "V1_0"
                },
                "PostAuthentication": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "PostConfirmation": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "PreAuthentication": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "PreSignUp": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "PreTokenGeneration": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "UserMigration": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                "VerifyAuthChallengeResponse": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction"
              },
              "MfaConfiguration": "OPTIONAL",
              "Policies": {
                "PasswordPolicy": {
                  "MinimumLength": 6,
                  "RequireLowercase": true,
                  "RequireNumbers": true,
                  "RequireSymbols": true,
                  "RequireUppercase": true,
                  "TemporaryPasswordValidityDays": 7
                }
              },
              "PoolName": "my-test-user-pool",
              "Schema": [
                {
                  "AttributeDataType": "Number",
                  "DeveloperOnlyAttribute": true,
                  "Mutable": true,
                  "Name": "mydev",
                  "NumberAttributeConstraints": {
                    "MaxValue": "99",
                    "MinValue": "1"
                  },
                  "Required": false,
                  "StringAttributeConstraints": {
                    "MaxLength": "99",
                    "MinLength": "1"
                  }
                }
              ],
              "SmsAuthenticationMessage": "Your verification code is {####}.",
              "SmsConfiguration": {
                "ExternalId": "my-role-external-id",
                "SnsCallerArn": "arn:aws:iam::123456789012:role/service-role/test-cognito-SMS-Role"
              },
              "SmsVerificationMessage": "Your verification code is {####}.",
              "UserAttributeUpdateSettings": {
                "AttributesRequireVerificationBeforeUpdate": [
                  "email"
                ]
              },
              "UsernameConfiguration": {
                "CaseSensitive": true
              },
              "UserPoolAddOns": {
                "AdvancedSecurityMode": "OFF"
              },
              "UserPoolTags": {
                "my-test-tag-key": "my-test-tag-key"
              },
              "VerificationMessageTemplate": {
                "DefaultEmailOption": "CONFIRM_WITH_CODE",
                "EmailMessage": "Your confirmation code is {####}",
                "EmailMessageByLink": "Choose this link to {##verify your email##}",
                "EmailSubject": "Here is your confirmation code",
                "EmailSubjectByLink": "Here is your confirmation link",
                "SmsMessage": "Your confirmation code is {####}"
              }
            },
            "output": {
              "UserPool": {
                "AccountRecoverySetting": {
                  "RecoveryMechanisms": [
                    {
                      "Name": "verified_email",
                      "Priority": 1
                    }
                  ]
                },
                "AdminCreateUserConfig": {
                  "AllowAdminCreateUserOnly": false,
                  "InviteMessageTemplate": {
                    "EmailMessage": "Your username is {username} and temporary password is {####}.",
                    "EmailSubject": "Your sign-in information",
                    "SMSMessage": "Your username is {username} and temporary password is {####}."
                  },
                  "UnusedAccountValidityDays": 7
                },
                "AliasAttributes": [
                  "email"
                ],
                "Arn": "arn:aws:cognito-idp:us-east-1:123456789012:userpool/us-east-1_EXAMPLE",
                "AutoVerifiedAttributes": [
                  "email"
                ],
                "CreationDate": 1689721665.239,
                "DeletionProtection": "ACTIVE",
                "DeviceConfiguration": {
                  "ChallengeRequiredOnNewDevice": true,
                  "DeviceOnlyRememberedOnUserPrompt": true
                },
                "EmailConfiguration": {
                  "ConfigurationSet": "my-test-ses-configuration-set",
                  "EmailSendingAccount": "DEVELOPER",
                  "From": "support@example.com",
                  "ReplyToEmailAddress": "support@example.com",
                  "SourceArn": "arn:aws:ses:us-east-1:123456789012:identity/support@example.com"
                },
                "EmailVerificationMessage": "Your verification code is {####}.",
                "EmailVerificationSubject": "Verify your email address",
                "EstimatedNumberOfUsers": 0,
                "Id": "us-east-1_EXAMPLE",
                "LambdaConfig": {
                  "CustomEmailSender": {
                    "LambdaArn": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                    "LambdaVersion": "V1_0"
                  },
                  "CustomMessage": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "CustomSMSSender": {
                    "LambdaArn": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                    "LambdaVersion": "V1_0"
                  },
                  "DefineAuthChallenge": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "InboundFederation": {
                    "LambdaArn": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                    "LambdaVersion": "V1_0"
                  },
                  "KMSKeyID": "arn:aws:kms:us-east-1:767671399759:key/4d43904c-8edf-4bb4-9fca-fb1a80e41cbe",
                  "PostAuthentication": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "PostConfirmation": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "PreAuthentication": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "PreSignUp": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "PreTokenGeneration": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "UserMigration": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction",
                  "VerifyAuthChallengeResponse": "arn:aws:lambda:us-east-1:123456789012:function:MyFunction"
                },
                "LastModifiedDate": 1689721665.239,
                "MfaConfiguration": "OPTIONAL",
                "Name": "my-test-user-pool",
                "Policies": {
                  "PasswordPolicy": {
                    "MinimumLength": 6,
                    "RequireLowercase": true,
                    "RequireNumbers": true,
                    "RequireSymbols": true,
                    "RequireUppercase": true,
                    "TemporaryPasswordValidityDays": 7
                  }
                },
                "SchemaAttributes": [
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": false,
                    "Name": "sub",
                    "Required": true,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "1"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "name",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "given_name",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "family_name",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "middle_name",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "nickname",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "preferred_username",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "profile",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "picture",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "website",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "email",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "Boolean",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "email_verified",
                    "Required": false
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "gender",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "birthdate",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "10",
                      "MinLength": "10"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "zoneinfo",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "locale",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "phone_number",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "Boolean",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "phone_number_verifie",
                    "Required": false
                  },
                  {
                    "AttributeDataType": "String",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "address",
                    "Required": false,
                    "StringAttributeConstraints": {
                      "MaxLength": "2048",
                      "MinLength": "0"
                    }
                  },
                  {
                    "AttributeDataType": "Number",
                    "DeveloperOnlyAttribute": false,
                    "Mutable": true,
                    "Name": "updated_at",
                    "NumberAttributeConstraints": {
                      "MinValue": "0"
                    },
                    "Required": false
                  },
                  {
                    "AttributeDataType": "Number",
                    "DeveloperOnlyAttribute": true,
                    "Mutable": true,
                    "Name": "dev:custom:mydev",
                    "NumberAttributeConstraints": {
                      "MaxValue": "99",
                      "MinValue": "1"
                    },
                    "Required": false
                  }
                ],
                "SmsAuthenticationMessage": "Your verification code is {####}.",
                "SmsConfiguration": {
                  "ExternalId": "my-role-external-id",
                  "SnsCallerArn": "arn:aws:iam::123456789012:role/service-role/test-cognito-SMS-Role",
                  "SnsRegion": "us-east-1"
                },
                "SmsVerificationMessage": "Your verification code is {####}.",
                "UserAttributeUpdateSettings": {
                  "AttributesRequireVerificationBeforeUpdate": [
                    "email"
                  ]
                },
                "UserPoolAddOns": {
                  "AdvancedSecurityMode": "OFF"
                },
                "UserPoolTags": {
                  "my-test-tag-key": "my-test-tag-value"
                },
                "UsernameConfiguration": {
                  "CaseSensitive": true
                },
                "VerificationMessageTemplate": {
                  "DefaultEmailOption": "CONFIRM_WITH_CODE",
                  "EmailMessage": "Your confirmation code is {####}",
                  "EmailMessageByLink": "Choose this link to {##verify your email##}",
                  "EmailSubject": "Here is your confirmation code",
                  "EmailSubjectByLink": "Here is your confirmation link",
                  "SmsMessage": "Your confirmation code is {####}"
                }
              }
            }
          }
```

### `CreateUserPoolClient`

- Creates an app client in a user pool. This operation sets basic and advanced configuration options.<br>Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your client until after you apply a branding style.<br>Important:<br>If you don't provide a value for an attribute, Amazon Cognito sets it to its default value.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateUserPoolClient`
- CLI: `aws cognito-idp create-user-pool-client`
- boto3: `create_user_pool_client` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateUserPoolClient`, `iam:PassRole`

Request (`CreateUserPoolClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to create an app client. |
| `ClientName` | string | yes | length 1..128; pattern `^[\w\s+=,.@-]+$` | A friendly name for the app client that you want to create. |
| `GenerateSecret` | boolean | no | model default `false` | When `true`, generates a client secret for the app client. Client secrets are used with server-side and machine-to-machine applications. Client secrets are automatically generated; you can't specify a secret value. For more information, see [App client types](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#user-pool-settings-client-app-client-types). |
| `ClientSecret` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | A custom client secret that you want to use for the app client. You cannot specify both GenerateSecret as true and provide a ClientSecret value. |
| `RefreshTokenValidity` | integer | no | range 0..315360000; model default `0` | The refresh token time limit. After this limit expires, your user can't use their refresh token. To specify the time unit for `RefreshTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `RefreshTokenValidity` as `10` and `TokenValidityUnits` as `days`, your user can refresh their session and retrieve new access and ID tokens for 10 days.<br>The default time unit for `RefreshTokenValidity` in an API request is days. You can't set `RefreshTokenValidity` to 0. If you do, Amazon Cognito overrides the value with the default value of 30 days. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your refresh tokens are valid for 30 days. |
| `AccessTokenValidity` | integer | no | range 1..86400 | The access token time limit. After this limit expires, your user can't use their access token. To specify the time unit for `AccessTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `AccessTokenValidity` to `10` and `TokenValidityUnits` to `hours`, your user can authorize access with their access token for 10 hours.<br>The default time unit for `AccessTokenValidity` in an API request is hours. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your access tokens are valid for one hour. |
| `IdTokenValidity` | integer | no | range 1..86400 | The ID token time limit. After this limit expires, your user can't use their ID token. To specify the time unit for `IdTokenValidity` as `seconds`, `minutes`, `hours`, or `days`, set a `TokenValidityUnits` value in your API request.<br>For example, when you set `IdTokenValidity` as `10` and `TokenValidityUnits` as `hours`, your user can authenticate their session with their ID token for 10 hours.<br>The default time unit for `IdTokenValidity` in an API request is hours. Valid range is displayed below in seconds.<br>If you don't specify otherwise in the configuration of your app client, your ID tokens are valid for one hour. |
| `TokenValidityUnits` | [TokenValidityUnitsType](shapes-2.md#tokenvalidityunitstype) | no |  | The units that validity times are represented in. The default unit for refresh tokens is days, and the default for ID and access tokens are hours. |
| `ReadAttributes` | list<string> | no |  | The list of user attributes that you want your app client to have read access to. After your user authenticates in your app, their access token authorizes them to read their own attribute value for any attribute in this list.<br>When you don't specify the `ReadAttributes` for your app client, your app can read the values of `email_verified`, `phone_number_verified`, and the standard attributes of your user pool. When your user pool app client has read access to these default attributes, `ReadAttributes` doesn't return any information. Amazon Cognito only populates `ReadAttributes` in the API response if you have specified your own custom set of read attributes. |
| `WriteAttributes` | list<string> | no |  | The list of user attributes that you want your app client to have write access to. After your user authenticates in your app, their access token authorizes them to set or modify their own attribute value for any attribute in this list.<br>When you don't specify the `WriteAttributes` for your app client, your app can write the values of all standard and custom attributes of your user pool. When your user pool has write access to these default attributes, `WriteAttributes` doesn't return any information. Amazon Cognito only populates `WriteAttributes` in the API response if you have specified your own custom set of write attributes.<br>User attributes are shared by all app clients in a user pool. A value that a user writes through one app client appears in the tokens that every app client issues for that user. If you use an attribute for authorization decisions, for example as a principal tag in an identity pool, remove that attribute from the `WriteAttributes` of every app client in your user pool. For more information, see [Using attributes for access control](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html).<br>If your app client allows users to sign in through an IdP, this array must include all attributes that you have mapped to IdP attributes. Amazon Cognito updates mapped attributes when users sign in to your application through an IdP. If your app client does not have write access to a mapped attribute, Amazon Cognito throws an error when it tries to update the attribute. For more information, see [Specifying IdP Attribute Mappings for Your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-specifying-attribute-mapping.html). |
| `ExplicitAuthFlows` | list<[ExplicitAuthFlowsType](shapes-1.md#explicitauthflowstype)> | no |  | The [authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html) that you want your user pool client to support. For each app client in your user pool, you can sign in your users with any combination of one or more flows, including with a user name and Secure Remote Password (SRP), a user name and password, or a custom authentication process that you define with Lambda functions.<br>Note:<br>If you don't specify a value for `ExplicitAuthFlows`, your app client supports `ALLOW_REFRESH_TOKEN_AUTH`, `ALLOW_USER_SRP_AUTH`, and `ALLOW_CUSTOM_AUTH`.<br>The values for authentication flow options include the following.<br>- `ALLOW_USER_AUTH`: Enable selection-based sign-in with `USER_AUTH`. This setting covers username-password, secure remote password (SRP), passwordless, and passkey authentication. This authentiation flow can do username-password and SRP authentication without other `ExplicitAuthFlows` permitting them. For example users can complete an SRP challenge through `USER_AUTH` without the flow `USER_SRP_AUTH` being active for the app client. This flow doesn't include `CUSTOM_AUTH`.<br>To activate this setting, your user pool must be in the [Essentials tier](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-features-essentials.html) or higher.<br>- `ALLOW_ADMIN_USER_PASSWORD_AUTH`: Enable admin based user password authentication flow `ADMIN_USER_PASSWORD_AUTH`. This setting replaces the `ADMIN_NO_SRP_AUTH` setting. With this authentication flow, your app passes a user name and password to Amazon Cognito in the request, instead of using the Secure Remote Password (SRP) protocol to securely transmit the password.<br>- `ALLOW_CUSTOM_AUTH`: Enable Lambda trigger based authentication.<br>- `ALLOW_USER_PASSWORD_AUTH`: Enable user password-based authentication. In this flow, Amazon Cognito receives the password in the request instead of using the SRP protocol to verify passwords.<br>- `ALLOW_USER_SRP_AUTH`: Enable SRP-based authentication.<br>- `ALLOW_REFRESH_TOKEN_AUTH`: Enable authflow to refresh tokens.<br>- `ALLOW_TOKEN_EXCHANGE_IMPERSONATION` – Use this flow to request `GetDerivedToken` token exchanges without an `ActorToken`. The issued token represents the subject user directly.<br>- `ALLOW_TOKEN_EXCHANGE_DELEGATION` – Use this flow to request `GetDerivedToken` token exchanges that include an `ActorToken`. The issued token carries an `act` claim that identifies the intermediary acting on the behalf of the subject.<br>In some environments, you will see the values `ADMIN_NO_SRP_AUTH`, `CUSTOM_AUTH_FLOW_ONLY`, or `USER_PASSWORD_AUTH`. You can't assign these legacy `ExplicitAuthFlows` values to user pool clients at the same time as values that begin with `ALLOW_`, like `ALLOW_USER_SRP_AUTH`. |
| `SupportedIdentityProviders` | list<string> | no |  | A list of provider names for the identity providers (IdPs) that are supported on this client. The following are supported: `COGNITO`, `Facebook`, `Google`, `SignInWithApple`, and `LoginWithAmazon`. You can also specify the names that you configured for the SAML and OIDC IdPs in your user pool, for example `MySAMLIdP` or `MyOIDCIdP`.<br>This parameter sets the IdPs that [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) will display on the login page for your app client. The removal of `COGNITO` from this list doesn't prevent authentication operations for local users with the user pools API in an Amazon Web Services SDK. The only way to prevent SDK-based authentication is to block access with a [WAF rule](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html). |
| `CallbackURLs` | list<string> | no | length 0..100 | A list of allowed redirect, or callback, URLs for managed login authentication. These URLs are the paths where you want to send your users' browsers after they complete authentication with managed login or a third-party IdP. Typically, callback URLs are the home of an application that uses OAuth or OIDC libraries to process authentication outcomes.<br>A redirect URI must meet the following requirements:<br>- Be an absolute URI.<br>- Be registered with the authorization server. Amazon Cognito doesn't accept authorization requests with `redirect_uri` values that aren't in the list of `CallbackURLs` that you provide in this parameter.<br>- Not include a fragment component.<br>See [OAuth 2.0 - Redirection Endpoint](https://tools.ietf.org/html/rfc6749#section-3.1.2).<br>Amazon Cognito requires HTTPS over HTTP except for callback URLs to `http://localhost`, `http://127.0.0.1` and `http://[::1]`. These callback URLs are for testing purposes only. You can specify custom TCP ports for your callback URLs.<br>App callback URLs such as `myapp://example` are also supported. |
| `LogoutURLs` | list<string> | no | length 0..100 | A list of allowed logout URLs for managed login authentication. When you pass `logout_uri` and `client_id` parameters to `/logout`, Amazon Cognito signs out your user and redirects them to the logout URL. This parameter describes the URLs that you want to be the permitted targets of `logout_uri`. A typical use of these URLs is when a user selects "Sign out" and you redirect them to your public homepage. For more information, see [Logout endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/logout-endpoint.html). |
| `DefaultRedirectURI` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The default redirect URI. In app clients with one assigned IdP, replaces `redirect_uri` in authentication requests. Must be in the `CallbackURLs` list. |
| `AllowedOAuthFlows` | list<[OAuthFlowType](shapes-1.md#oauthflowtype)> | no | length 0..3 | The OAuth grant types that you want your app client to generate for clients in managed login authentication. To create an app client that generates client credentials grants, you must add `client_credentials` as the only allowed OAuth flow.<br>code<br>Use a code grant flow, which provides an authorization code as the response. This code can be exchanged for access tokens with the `/oauth2/token` endpoint.<br>implicit<br>Issue the access token, and the ID token when scopes like `openid` and `profile` are requested, directly to your user.<br>client_credentials<br>Issue the access token from the `/oauth2/token` endpoint directly to a non-person user, authorized by a combination of the client ID and client secret. |
| `AllowedOAuthScopes` | list<string> | no | length 0..50 | The OAuth, OpenID Connect (OIDC), and custom scopes that you want to permit your app client to authorize access with. Scopes govern access control to user pool self-service API operations, user data from the `userInfo` endpoint, and third-party APIs. Scope values include `phone`, `email`, `openid`, and `profile`. The `aws.cognito.signin.user.admin` scope authorizes user self-service operations. Custom scopes with resource servers authorize access to external APIs. |
| `AllowedOAuthFlowsUserPoolClient` | boolean | no | model default `false` | Set to `true` to use OAuth 2.0 authorization server features in your app client.<br>This parameter must have a value of `true` before you can configure the following features in your app client.<br>- `CallBackURLs`: Callback URLs.<br>- `LogoutURLs`: Sign-out redirect URLs.<br>- `AllowedOAuthScopes`: OAuth 2.0 scopes.<br>- `AllowedOAuthFlows`: Support for authorization code, implicit, and client credentials OAuth 2.0 grants.<br>To use authorization server features, configure one of these features in the Amazon Cognito console or set `AllowedOAuthFlowsUserPoolClient` to `true` in a `CreateUserPoolClient` or `UpdateUserPoolClient` API request. If you don't set a value for `AllowedOAuthFlowsUserPoolClient` in a request with the CLI or SDKs, it defaults to `false`. When `false`, only SDK-based API sign-in is permitted. |
| `AnalyticsConfiguration` | [AnalyticsConfigurationType](shapes-1.md#analyticsconfigurationtype) | no |  | The user pool analytics configuration for collecting metrics and sending them to your Amazon Pinpoint campaign.<br>In Amazon Web Services Regions where Amazon Pinpoint isn't available, user pools might not have access to analytics or might be configurable with campaigns in the US East (N. Virginia) Region. For more information, see [Using Amazon Pinpoint analytics](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-pinpoint-integration.html). |
| `PreventUserExistenceErrors` | [PreventUserExistenceErrorTypes](shapes-2.md#preventuserexistenceerrortypes) | no |  | When `ENABLED`, suppresses messages that might indicate a valid user exists when someone attempts sign-in. This parameters sets your preference for the errors and responses that you want Amazon Cognito APIs to return during authentication, account confirmation, and password recovery when the user doesn't exist in the user pool. When set to `ENABLED` and the user doesn't exist, authentication returns an error indicating either the username or password was incorrect. Account confirmation and password recovery return a response indicating a code was sent to a simulated destination. When set to `LEGACY`, those APIs return a `UserNotFoundException` exception if the user doesn't exist in the user pool.<br>Defaults to `LEGACY`. |
| `EnableTokenRevocation` | boolean | no |  | Activates or deactivates [token revocation](https://docs.aws.amazon.com/cognito/latest/developerguide/token-revocation.html) in the target app client.<br>If you don't include this parameter, token revocation is automatically activated for the new user pool client. |
| `EnablePropagateAdditionalUserContextData` | boolean | no |  | When `true`, your application can include additional `UserContextData` in authentication requests. This data includes the IP address, and contributes to analysis by threat protection features. For more information about propagation of user context data, see [Adding session data to API requests](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-device-fingerprint). If you don’t include this parameter, you can't send the source IP address to Amazon Cognito threat protection features. You can only activate `EnablePropagateAdditionalUserContextData` in an app client that has a client secret. |
| `AuthSessionValidity` | integer | no | range 3..15 | Amazon Cognito creates a session token for each API request in an authentication flow. `AuthSessionValidity` is the duration, in minutes, of that session token. Your user pool native user must respond to each authentication challenge before the session expires. |
| `RefreshTokenRotation` | [RefreshTokenRotationType](shapes-2.md#refreshtokenrotationtype) | no |  | The configuration of your app client for refresh token rotation. When enabled, your app client issues new ID, access, and refresh tokens when users renew their sessions with refresh tokens. When disabled, token refresh issues only ID and access tokens. |
| `PublishSecretsInAWSSecretsManager` | boolean | no |  | Specifies whether Amazon Cognito stores and manages this app client's secret in [Amazon Web Services Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) instead of returning the plaintext value. Applies only when `GenerateSecret` is `true`. When you set this parameter to `true`, the response returns `ClientSecretArn` instead of `ClientSecret`. Amazon Cognito starts the first rotation of the secret right away, and then rotates the secret every 7 days by default. You can change the rotation schedule in Secrets Manager.<br>Defaults to `false`. If you don't set this parameter, Amazon Cognito doesn't manage the secret in Secrets Manager and returns the plaintext `ClientSecret` value. The Amazon Cognito console turns on this option by default when it creates an app client with a generated client secret. |

Response (`CreateUserPoolClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolClient` | [UserPoolClientType](shapes-2.md#userpoolclienttype) |  | The details of the new app client. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidOAuthFlowException`](shapes-1.md#invalidoauthflowexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ScopeDoesNotExistException`](shapes-2.md#scopedoesnotexistexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateUserPoolDomain`

- A user pool domain hosts managed login, an authorization server and web server for authentication in your application. This operation creates a new user pool prefix domain or custom domain and sets the managed login branding version. Set the branding version to `1` for hosted UI (classic) or `2` for managed login. When you choose a custom domain, you must provide an SSL certificate in the US East (N. Virginia) Amazon Web Services Region in your request.<br>Your prefix domain might take up to one minute to take effect. Your custom domain is online within five minutes, but it can take up to one hour to distribute your SSL certificate.<br>For more information about adding a custom domain to your user pool, see [Configuring a user pool domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateUserPoolDomain`
- CLI: `aws cognito-idp create-user-pool-domain`
- boto3: `create_user_pool_domain` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateUserPoolDomain`

Request (`CreateUserPoolDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The domain string. For custom domains, this is the fully-qualified domain name, such as `auth.example.com`. For prefix domains, this is the prefix alone, such as `myprefix`. A prefix value of `myprefix` for a user pool in the `us-east-1` Region results in a domain of `myprefix.auth.us-east-1.amazoncognito.com`. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to add a domain. |
| `ManagedLoginVersion` | integer | no |  | The version of managed login branding that you want to apply to your domain. A value of `1` indicates hosted UI (classic) and a version of `2` indicates managed login.<br>Managed login requires that your user pool be configured for any [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) other than `Lite`.<br>A `ManagedLoginVersion` value of `2` does not activate managed login pages for your app client. When you create an app client programmatically, your app client has no branding style. To use managed login, create a branding style using the [CreateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html) operation. When you use the console, Amazon Cognito assigns a default branding style automatically. When you use the API or an SDK, you must create a branding style yourself. |
| `CustomDomainConfig` | [CustomDomainConfigType](shapes-1.md#customdomainconfigtype) | no |  | The configuration for a custom domain. Configures your domain with an Certificate Manager certificate in the `us-east-1` Region.<br>Provide this parameter only if you want to use a [custom domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html) for your user pool. Otherwise, you can omit this parameter and use a [prefix domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain-prefix.html) instead.<br>When you create a custom domain, the passkey RP ID defaults to the custom domain. If you had a prefix domain active, this will cause passkey integration for your prefix domain to stop working due to a mismatch in RP ID. To keep the prefix domain passkey integration working, you can explicitly set RP ID to the prefix domain. |
| `Routing` | [RoutingType](shapes-2.md#routingtype) | no |  | The configuration of routing for requests to the domain for replicas of a replicated user pool. The routing configuration is currently only supported for custom domains. |

Response (`CreateUserPoolDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginVersion` | integer |  | The version of managed login branding applied your domain. A value of `1` indicates hosted UI (classic) and a version of `2` indicates managed login. |
| `CloudFrontDomain` | string | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The fully-qualified domain name (FQDN) of the Amazon CloudFront distribution that hosts your managed login or classic hosted UI pages. Your domain-name authority must have an alias record that points requests for your custom domain to this FQDN. Amazon Cognito returns this value if you set a custom domain with `CustomDomainConfig`. If you set an Amazon Cognito prefix domain, this parameter returns null. |
| `Routing` | [RoutingType](shapes-2.md#routingtype) |  | The routing configuration that was applied to the user pool domain. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `CreateUserPoolReplica`

- Creates a replica of an existing user pool in a specified Amazon Web Services Region. The replica enables multi-region replication for high availability and disaster recovery. To create a replica, you must have permissions to create user pools in the target Region.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.CreateUserPoolReplica`
- CLI: `aws cognito-idp create-user-pool-replica`
- boto3: `create_user_pool_replica` (client `cognito-idp`)
- IAM actions: `cognito-idp:CreateUserPoolReplica`

Request (`CreateUserPoolReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool to replicate. |
| `RegionName` | string | yes | length 5..32 | The Amazon Web Services Region where you want to create the replica user pool. |
| `UserPoolTags` | map<string, string> | no |  | A map of tags to assign to the replica user pool. Each tag consists of a key and an optional value, both of which you define. You can maintain tags independently on replica user pools. |

Response (`CreateUserPoolReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolReplica` | [UserPoolReplicaType](shapes-2.md#userpoolreplicatype) |  | Information about the created user pool replica, including its status and role. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserPoolTaggingException`](shapes-2.md#userpooltaggingexception)

Example from the model (`smithy.api#examples` of `CreateUserPoolReplica`, lines 9294-9309 of the model file, verbatim): Example create a replica of a user pool in a new Region

```json
          {
            "title": "Example create a replica of a user pool in a new Region",
            "documentation": "The following example creates a replica of a user pool in the ap-south-1 Region.",
            "input": {
              "UserPoolId": "us-east-1_abcd12345",
              "RegionName": "ap-south-1"
            },
            "output": {
              "UserPoolReplica": {
                "RegionName": "ap-south-1",
                "Status": "CREATING",
                "Role": "SECONDARY",
                "UserPoolArn": "arn:aws:cognito-idp:ap-south-1:123456789012:userpool/us-east-1_abcd12345"
              }
            }
          }
```

### `DeleteCIMDPolicy`

- Deletes a Client ID Metadata Document (CIMD) policy.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteCIMDPolicy`
- CLI: `aws cognito-idp delete-cimd-policy`
- boto3: `delete_cimd_policy` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteCIMDPolicy`

Request (`DeleteCIMDPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the CIMD policy. |
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy that you want to delete. |

Response (`DeleteCIMDPolicyResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteGroup`

- Deletes a group from the specified user pool. When you delete a group, that group no longer contributes to users' `cognito:preferred_group` or `cognito:groups` claims, and no longer influence access-control decision that are based on group membership. For more information about user pool groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteGroup`
- CLI: `aws cognito-idp delete-group`
- boto3: `delete_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteGroup`

Request (`DeleteGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group that you want to delete. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the group. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteIdentityProvider`

- Deletes a user pool identity provider (IdP). After you delete an IdP, users can no longer sign in to your user pool through that IdP. For more information about user pool IdPs, see [Third-party IdP sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteIdentityProvider`
- CLI: `aws cognito-idp delete-identity-provider`
- boto3: `delete_identity_provider` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteIdentityProvider`

Request (`DeleteIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the identity provider. |
| `ProviderName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the IdP that you want to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnsupportedIdentityProviderException`](shapes-2.md#unsupportedidentityproviderexception)

### `DeleteManagedLoginBranding`

- Deletes a managed login branding style. When you delete a style, you delete the branding association for an app client. When an app client doesn't have a style assigned, your managed login pages for that app client are nonfunctional until you create a new style or switch the domain branding version.<br>Note:<br>You can't delete a style that more than one app client displays. Remove the additional assignments with before you delete the style.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteManagedLoginBranding`
- CLI: `aws cognito-idp delete-managed-login-branding`
- boto3: `delete_managed_login_branding` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteManagedLoginBranding`

Request (`DeleteManagedLoginBrandingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagedLoginBrandingId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the managed login branding style that you want to delete. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the managed login branding style that you want to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteResourceServer`

- Deletes a resource server. After you delete a resource server, users can no longer generate access tokens with scopes that are associate with that resource server.<br>Resource servers are associated with custom scopes and machine-to-machine (M2M) authorization. For more information, see [Access control with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteResourceServer`
- CLI: `aws cognito-idp delete-resource-server`
- boto3: `delete_resource_server` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteResourceServer`

Request (`DeleteResourceServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the resource server. |
| `Identifier` | string | yes | length 1..256; pattern `^[\x21\x23-\x5B\x5D-\x7E]+$` | The identifier of the resource server that you want to delete. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteTerms`

- Deletes the terms documents with the requested ID from your app client.<br>Note:<br>You can't delete terms documents that more than one app client displays. Remove the additional assignments with before you delete the documents.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteTerms`
- CLI: `aws cognito-idp delete-terms`
- boto3: `delete_terms` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteTerms`

Request (`DeleteTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents that you want to delete. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents that you want to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteUser`

- Deletes the profile of the currently signed-in user. A deleted user profile can no longer be used to sign in and can't be restored.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUser`
- CLI: `aws cognito-idp delete-user`
- boto3: `delete_user` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUser`

Request (`DeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response: none

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `DeleteUserAttributes`

- Deletes attributes from the currently signed-in user. For example, your application can submit a request to this operation when a user wants to remove their `birthdate` attribute value.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUserAttributes`
- CLI: `aws cognito-idp delete-user-attributes`
- boto3: `delete_user_attributes` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUserAttributes`

Request (`DeleteUserAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserAttributeNames` | list<string> | yes |  | An array of strings representing the user attribute names you want to delete.<br>For custom attributes, you must prepend the `custom:` prefix to the attribute name, for example `custom:department`. |
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`DeleteUserAttributesResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `DeleteUserPool`

- Deletes a user pool. After you delete a user pool, users can no longer sign in to any associated applications.<br>When you delete a user pool, it's no longer visible or operational in your Amazon Web Services account. Amazon Cognito retains deleted user pools in an inactive state for 14 days, then begins a cleanup process that fully removes them from Amazon Web Services systems. In case of accidental deletion, contact Amazon Web Services Support within 14 days for restoration assistance.<br>Amazon Cognito begins full deletion of all resources from deleted user pools after 14 days. In the case of large user pools, the cleanup process might take significant additional time before all user data is permanently deleted.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUserPool`
- CLI: `aws cognito-idp delete-user-pool`
- boto3: `delete_user_pool` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUserPool`

Request (`DeleteUserPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to delete. |

Response: none

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserImportInProgressException`](shapes-2.md#userimportinprogressexception)

### `DeleteUserPoolClient`

- Deletes a user pool app client. After you delete an app client, users can no longer sign in to the associated application.<br>Note:<br>Deleting an app client doesn't delete the managed login branding style or the terms documents that the app client displayed. Those resources remain in your user pool, and you can assign them to other app clients or delete them.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUserPoolClient`
- CLI: `aws cognito-idp delete-user-pool-client`
- boto3: `delete_user_pool_client` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUserPoolClient`

Request (`DeleteUserPoolClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the user pool app client that you want to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteUserPoolClientSecret`

- Deletes a specific client secret from a user pool app client. You cannot delete the last remaining secret for an app client.<br>When you delete the secret that the app client had when you created it, `DescribeUserPoolClient` and `UpdateUserPoolClient` no longer return `ClientSecret` for the app client.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUserPoolClientSecret`
- CLI: `aws cognito-idp delete-user-pool-client-secret`
- boto3: `delete_user_pool_client_secret` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUserPoolClientSecret`

Request (`DeleteUserPoolClientSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client from which you want to delete the secret. |
| `ClientSecretId` | string | yes | length 1..128 | The unique identifier of the client secret you want to delete. |

Response (`DeleteUserPoolClientSecretResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteUserPoolDomain`

- Given a user pool ID and domain identifier, deletes a user pool domain. After you delete a user pool domain, your managed login pages and authorization server are no longer available.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUserPoolDomain`
- CLI: `aws cognito-idp delete-user-pool-domain`
- boto3: `delete_user_pool_domain` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUserPoolDomain`

Request (`DeleteUserPoolDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The domain that you want to delete. For custom domains, this is the fully-qualified domain name like `auth.example.com`. For Amazon Cognito prefix domains, this is the prefix alone, like `myprefix`. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to delete the domain. |

Response (`DeleteUserPoolDomainResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DeleteUserPoolReplica`

- Deletes a secondary replica user pool. You can only delete replicas that are in the INACTIVE status. This operation must be called from the primary Region.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteUserPoolReplica`
- CLI: `aws cognito-idp delete-user-pool-replica`
- boto3: `delete_user_pool_replica` (client `cognito-idp`)
- IAM actions: `cognito-idp:DeleteUserPoolReplica`

Request (`DeleteUserPoolReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the replica to delete. |
| `RegionName` | string | yes | length 5..32 | The Amazon Web Services Region of the replica to delete. |

Response (`DeleteUserPoolReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolReplica` | [UserPoolReplicaType](shapes-2.md#userpoolreplicatype) |  | Information about the deleted user pool replica. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `DeleteUserPoolReplica`, lines 10434-10449 of the model file, verbatim): Example delete a user pool replica

```json
          {
            "title": "Example delete a user pool replica",
            "documentation": "The following example deletes a user pool replica in the us-east-2 Region.",
            "input": {
              "UserPoolId": "us-west-2_abcd12345",
              "RegionName": "us-east-2"
            },
            "output": {
              "UserPoolReplica": {
                "RegionName": "us-east-2",
                "Status": "DELETING",
                "Role": "SECONDARY",
                "UserPoolArn": "arn:aws:cognito-idp:us-east-2:123456789012:userpool/us-west-2_abcd12345"
              }
            }
          }
```

### `DeleteWebAuthnCredential`

- Deletes a registered passkey, or WebAuthn, authenticator for the currently signed-in user.<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DeleteWebAuthnCredential`
- CLI: `aws cognito-idp delete-web-authn-credential`
- boto3: `delete_web_authn_credential` (client `cognito-idp`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteWebAuthnCredentialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | yes | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `CredentialId` | string | yes | length 0..131072 | The unique identifier of the passkey that you want to delete. |

Response (`DeleteWebAuthnCredentialResponse`):

(no members)

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeCIMDPolicy`

- Returns the configuration of a Client ID Metadata Document (CIMD) policy.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeCIMDPolicy`
- CLI: `aws cognito-idp describe-cimd-policy`
- boto3: `describe_cimd_policy` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeCIMDPolicy`

Request (`DescribeCIMDPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the CIMD policy. |
| `CIMDPolicyId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the CIMD policy that you want to describe. |

Response (`DescribeCIMDPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CIMDPolicy` | [CIMDPolicyType](shapes-1.md#cimdpolicytype) |  | The configuration of the requested CIMD policy. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeIdentityProvider`

- Given a user pool ID and identity provider (IdP) name, returns details about the IdP.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeIdentityProvider`
- CLI: `aws cognito-idp describe-identity-provider`
- boto3: `describe_identity_provider` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeIdentityProvider`

Request (`DescribeIdentityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that has the IdP that you want to describe.. |
| `ProviderName` | string | yes | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the IdP that you want to describe. |

Response (`DescribeIdentityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityProvider` | [IdentityProviderType](shapes-1.md#identityprovidertype) |  | The details of the requested IdP. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeManagedLoginBranding`

- Given the ID of a managed login branding style, returns detailed information about the style.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeManagedLoginBranding`
- CLI: `aws cognito-idp describe-managed-login-branding`
- boto3: `describe_managed_login_branding` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeManagedLoginBranding`

Request (`DescribeManagedLoginBrandingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the managed login branding style that you want to get information about. |
| `ManagedLoginBrandingId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the managed login branding style that you want to get more information about. |
| `ReturnMergedResources` | boolean | no | model default `false` | When `true`, returns values for branding options that are unchanged from Amazon Cognito defaults. When `false` or when you omit this parameter, returns only values that you customized in your branding style. |

Response (`DescribeManagedLoginBrandingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBranding` | [ManagedLoginBrandingType](shapes-1.md#managedloginbrandingtype) |  | The details of the requested branding style. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeManagedLoginBrandingByClient`

- Given the ID of a user pool app client, returns detailed information about the style assigned to the app client.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeManagedLoginBrandingByClient`
- CLI: `aws cognito-idp describe-managed-login-branding-by-client`
- boto3: `describe_managed_login_branding_by_client` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeManagedLoginBrandingByClient`

Request (`DescribeManagedLoginBrandingByClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client where you want more information about the managed login branding style. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The app client that's assigned to the branding style that you want more information about. |
| `ReturnMergedResources` | boolean | no | model default `false` | When `true`, returns values for branding options that are unchanged from Amazon Cognito defaults. When `false` or when you omit this parameter, returns only values that you customized in your branding style. |

Response (`DescribeManagedLoginBrandingByClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedLoginBranding` | [ManagedLoginBrandingType](shapes-1.md#managedloginbrandingtype) |  | The details of the requested branding style. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribePointInTimeRecovery`

- Returns details about a point-in-time recovery of a user pool, including its status and the point in time that it restores the user pool to. After Amazon Cognito generates the recovery preview, the response also includes the number of entities that the recovery creates, updates, and deletes. Review the preview before you apply the recovery with a request or discard it with a request.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribePointInTimeRecovery`
- CLI: `aws cognito-idp describe-point-in-time-recovery`
- boto3: `describe_point_in_time_recovery` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribePointInTimeRecovery`

Request (`DescribePointInTimeRecoveryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the recovery that you want to describe. |
| `RestoreId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\b[0-9a-f]{12}$` | The ID of the recovery that you want to describe. Amazon Cognito returns this ID in the response to an `InitiatePointInTimeRecovery` request. |

Response (`DescribePointInTimeRecoveryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Restoration` | [RestorationType](shapes-2.md#restorationtype) |  | The details of the requested recovery, including its status, the point in time that it restores the user pool to, and the recovery preview. |

Errors: [`FeatureUnavailableInTierException`](shapes-1.md#featureunavailableintierexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeResourceServer`

- Describes a resource server. For more information about resource servers, see [Access control with resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeResourceServer`
- CLI: `aws cognito-idp describe-resource-server`
- boto3: `describe_resource_server` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeResourceServer`

Request (`DescribeResourceServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that hosts the resource server. |
| `Identifier` | string | yes | length 1..256; pattern `^[\x21\x23-\x5B\x5D-\x7E]+$` | A unique resource server identifier for the resource server. The identifier can be an API friendly name like `solar-system-data`. You can also set an API URL like `https://solar-system-data-api.example.com` as your identifier.<br>Amazon Cognito represents scopes in the access token in the format `$resource-server-identifier/$scope`. Longer scope-identifier strings increase the size of your access tokens. |

Response (`DescribeResourceServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceServer` | [ResourceServerType](shapes-2.md#resourceservertype) |  | The details of the requested resource server. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeRiskConfiguration`

- Given an app client or user pool ID where threat protection is configured, describes the risk configuration. This operation returns details about adaptive authentication, compromised credentials, and IP-address allow- and denylists. For more information about threat protection, see [Threat protection](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeRiskConfiguration`
- CLI: `aws cognito-idp describe-risk-configuration`
- boto3: `describe_risk_configuration` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeRiskConfiguration`

Request (`DescribeRiskConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool with the risk configuration that you want to inspect. You can apply default risk configuration at the user pool level and further customize it from user pool defaults at the app-client level. Specify `ClientId` to inspect client-level configuration, or `UserPoolId` to inspect pool-level configuration. |
| `ClientId` | string | no | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client with the risk configuration that you want to inspect. You can apply default risk configuration at the user pool level and further customize it from user pool defaults at the app-client level. Specify `ClientId` to inspect client-level configuration, or `UserPoolId` to inspect pool-level configuration. |

Response (`DescribeRiskConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RiskConfiguration` | [RiskConfigurationType](shapes-2.md#riskconfigurationtype) |  | The details of the requested risk configuration. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserPoolAddOnNotEnabledException`](shapes-2.md#userpooladdonnotenabledexception)

### `DescribeTerms`

- Returns details for the requested terms documents ID. For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeTerms`
- CLI: `aws cognito-idp describe-terms`
- boto3: `describe_terms` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeTerms`

Request (`DescribeTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TermsId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[4][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The ID of the terms documents that you want to describe. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents that you want to describe. |

Response (`DescribeTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Terms` | [TermsType](shapes-2.md#termstype) |  | A summary of the requested terms documents. Includes a unique identifier for later changes to the terms documents. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeTermsByClient`

- Returns details for the terms documents that are associated with an app client, identified by the app client ID, user pool ID, and terms name. For more information, see [Terms documents](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-terms-documents).<br>To call `DescribeTermsByClient`, you must have the `cognito-idp:DescribeTermsByClient` Identity and Access Management (IAM) permission. An IAM policy that denies `cognito-idp:DescribeTerms` also denies requests to `DescribeTermsByClient`.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeTermsByClient`
- CLI: `aws cognito-idp describe-terms-by-client`
- boto3: `describe_terms_by_client` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeTerms`, `cognito-idp:DescribeTermsByClient`

Request (`DescribeTermsByClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that the terms documents are associated with. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the terms documents that you want to describe. |
| `TermsName` | string | yes | pattern `^(terms-of-use\|privacy-policy)$` | The name of the terms documents that you want to describe. |

Response (`DescribeTermsByClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Terms` | [TermsType](shapes-2.md#termstype) |  | A summary of the requested terms documents, including a unique identifier for later changes to the terms documents. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeUserImportJob`

- Describes a user import job. For more information about user CSV import, see [Importing users from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeUserImportJob`
- CLI: `aws cognito-idp describe-user-import-job`
- boto3: `describe_user_import_job` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeUserImportJob`

Request (`DescribeUserImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that's associated with the import job. |
| `JobId` | string | yes | length 1..55; pattern `^import-[0-9a-zA-Z-]+$` | The Id of the user import job that you want to describe. |

Response (`DescribeUserImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserImportJob` | [UserImportJobType](shapes-2.md#userimportjobtype) |  | The details of the user import job. Includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeUserPool`

- Given a user pool ID, returns configuration information. This operation is useful when you want to inspect an existing user pool and programmatically replicate the configuration to another user pool.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeUserPool`
- CLI: `aws cognito-idp describe-user-pool`
- boto3: `describe_user_pool` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeUserPool`

Request (`DescribeUserPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool you want to describe. |

Response (`DescribeUserPoolResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPool` | [UserPoolType](shapes-2.md#userpooltype) |  | The details of the requested user pool. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserPoolTaggingException`](shapes-2.md#userpooltaggingexception)

### `DescribeUserPoolClient`

- Given an app client ID, returns configuration information. This operation is useful when you want to inspect an existing app client and programmatically replicate the configuration to another app client. For more information about app clients, see [App clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html).<br>The response includes `ClientSecret` only when Amazon Cognito generated the app client's original secret and you haven't deleted it. The response doesn't include custom secrets that you provided, or secrets that you added with `AddUserPoolClientSecret`. After you delete the original secret with `DeleteUserPoolClientSecret`, the response doesn't include `ClientSecret`. To get the IDs and creation dates of all of an app client's secrets without their values, use `ListUserPoolClientSecrets`.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeUserPoolClient`
- CLI: `aws cognito-idp describe-user-pool-client`
- boto3: `describe_user_pool_client` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeUserPoolClient`

Request (`DescribeUserPoolClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the app client you want to describe. |
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that you want to describe. |

Response (`DescribeUserPoolClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolClient` | [UserPoolClientType](shapes-2.md#userpoolclienttype) |  | The details of the request app client. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeUserPoolDomain`

- Given a user pool domain name, returns information about the domain configuration.<br>Note:<br>This operation doesn't return results when you query a prefix domain in a secondary Region. Prefix domains are Region-specific and can only be described in the Region where they were created. To describe a prefix domain for a replica user pool, make the request to the primary Region's endpoint.<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.DescribeUserPoolDomain`
- CLI: `aws cognito-idp describe-user-pool-domain`
- boto3: `describe_user_pool_domain` (client `cognito-idp`)
- IAM actions: `cognito-idp:DescribeUserPoolDomain`

Request (`DescribeUserPoolDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..63; pattern `^[a-z0-9](?:[a-z0-9\-]{0,61}[a-z0-9])?$` | The domain that you want to describe. For custom domains, this is the fully-qualified domain name, such as `auth.example.com`. For Amazon Cognito prefix domains, this is the prefix alone, such as `auth`. |

Response (`DescribeUserPoolDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainDescription` | [DomainDescriptionType](shapes-1.md#domaindescriptiontype) |  | The details of the requested user pool domain. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `ForgetDevice`

- Given a device key, deletes a remembered device as the currently signed-in user. For more information about device authentication, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ForgetDevice`
- CLI: `aws cognito-idp forget-device`
- boto3: `forget_device` (client `cognito-idp`)
- IAM actions: `cognito-idp:ForgetDevice`

Request (`ForgetDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The unique identifier, or device key, of the device that the user wants to forget. |

Response: none

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `ForgotPassword`

- Sends a password-reset confirmation code to the email address or phone number of the requested username. The message delivery method is determined by the user's available attributes and the `AccountRecoverySetting` configuration of the user pool.<br>For the `Username` parameter, you can use the username or an email, phone, or preferred username alias.<br>If neither a verified phone number nor a verified email exists, Amazon Cognito responds with an `InvalidParameterException` error . If your app client has a client secret and you don't provide a `SECRET_HASH` parameter, this API returns `NotAuthorizedException`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).<br>Note:<br>This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with [Amazon Pinpoint](https://console.aws.amazon.com/pinpoint/home/). Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.<br>If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In [sandbox mode](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see [SMS message settings for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html) in the Amazon Cognito Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.ForgotPassword`
- CLI: `aws cognito-idp forgot-password`
- boto3: `forgot_password` (client `cognito-idp`)
- IAM actions: `cognito-idp:ForgotPassword`

Request (`ForgotPasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the user pool app client associated with the current signed-in user. |
| `SecretHash` | string | no | length 1..128; pattern `^[\w+=/]+$`; sensitive | A keyed-hash message authentication code (HMAC) calculated using the secret key of a user pool client and username plus the client ID in the message. For more information about `SecretHash`, see [Computing secret hash values](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html#cognito-user-pools-computing-secret-hash). |
| `UserContextData` | [UserContextDataType](shapes-2.md#usercontextdatatype) | no | sensitive | Contextual data about your user session like the device fingerprint, IP address, or location. Amazon Cognito threat protection evaluates the risk of an authentication event based on the context that your app generates and passes to Amazon Cognito when it makes API requests.<br>For more information, see [Collecting data for threat protection in applications](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-viewing-threat-protection-app.html). |
| `Username` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | The name of the user that you want to query or modify. The value of this parameter is typically your user's username, but it can be any of their alias attributes. If `username` isn't an alias attribute in your user pool, this value must be the `sub` of a local user or the username of a user from a third-party IdP. |
| `AnalyticsMetadata` | [AnalyticsMetadataType](shapes-1.md#analyticsmetadatatype) | no |  | Information that supports analytics outcomes with Amazon Pinpoint, including the user's endpoint ID. The endpoint ID is a destination for Amazon Pinpoint push notifications, for example a device identifier, email address, or phone number. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`ForgotPasswordResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeDeliveryDetails` | [CodeDeliveryDetailsType](shapes-1.md#codedeliverydetailstype) |  | Information about the phone number or email address that Amazon Cognito sent the password-recovery code to. |

Errors: [`CodeDeliveryFailureException`](shapes-1.md#codedeliveryfailureexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidEmailRoleAccessPolicyException`](shapes-1.md#invalidemailroleaccesspolicyexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidSmsRoleAccessPolicyException`](shapes-1.md#invalidsmsroleaccesspolicyexception), [`InvalidSmsRoleTrustRelationshipException`](shapes-1.md#invalidsmsroletrustrelationshipexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetCSVHeader`

- Given a user pool ID, generates a comma-separated value (CSV) list populated with available user attributes in the user pool. This list is the header for the CSV file that determines the users in a user import job. Save the content of `CSVHeader` in the response as a `.csv` file and populate it with the usernames and attributes of users that you want to import. For more information about CSV user import, see [Importing users from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetCSVHeader`
- CLI: `aws cognito-idp get-csv-header`
- boto3: `get_csv_header` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetCSVHeader`

Request (`GetCSVHeaderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that you want to import users into. |

Response (`GetCSVHeaderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserPoolId` | string | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the requested user pool. |
| `CSVHeader` | list<string> |  | A comma-separated list of attributes from your user pool. Save this output to a `.csv` file and populate it with the attributes of the users that you want to import. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetClientToken`

- Issues an access token for machine-to-machine (M2M) authorization. Your app client provides its client ID and secret, and receives an access token that authorizes requests to your resource servers.<br>To use this operation, you must configure the app client with a client secret and enable the `ALLOW_CLIENT_TOKEN_AUTH` authentication flow. The `ALLOW_CLIENT_TOKEN_AUTH` flow is mutually exclusive with user authentication flows. It must be the only authentication flow that you configure for the app client. For more information, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetClientToken`
- CLI: `aws cognito-idp get-client-token`
- boto3: `get_client_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetClientToken`

Request (`GetClientTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that requests the access token. The app client must have a client secret and the `ALLOW_CLIENT_TOKEN_AUTH` authentication flow. |
| `Secret` | string | yes | length 24..64; pattern `^[\w+]+$`; sensitive | An active secret for the app client. |
| `Scopes` | list<string> | no | length 0..50 | The custom scopes to authorize in the access token, in the format `resource-server-identifier/scope-name`. Each scope must belong to a resource server in your user pool. If you don't specify any scopes, Amazon Cognito authorizes the scopes that are configured for the app client. |
| `ClientMetadata` | map<string, string> | no |  | A map of custom key-value pairs that you can provide as input for any custom workflows that this action triggers. You create custom workflows by assigning Lambda functions to user pool triggers.<br>When Amazon Cognito invokes any of these functions, it passes a JSON payload, which the function receives as input. This payload contains a `clientMetadata` attribute that provides the data that you assigned to the ClientMetadata parameter in your request. In your function code, you can process the `clientMetadata` value to enhance your workflow for your specific needs.<br>To review the Lambda trigger types that Amazon Cognito invokes at runtime with API requests, see [Connecting API actions to Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#lambda-triggers-by-event) in the Amazon Cognito Developer Guide.<br>Note:<br>When you use the `ClientMetadata` parameter, note that Amazon Cognito won't do the following:<br>- Store the `ClientMetadata` value. This data is available only to Lambda triggers that are assigned to a user pool to support custom workflows. If your user pool configuration doesn't include triggers, the `ClientMetadata` parameter serves no purpose.<br>- Validate the `ClientMetadata` value.<br>- Encrypt the `ClientMetadata` value. Don't send sensitive information in this parameter. |

Response (`GetClientTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientAuthenticationResult` | [ClientAuthenticationResultType](shapes-1.md#clientauthenticationresulttype) |  | The access token that Amazon Cognito issues for the app client, and its metadata. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `GetClientToken`, lines 12947-12964 of the model file, verbatim): Example – Get an access token for machine-to-machine authorization

```json
          {
            "title": "Example \u2013 Get an access token for machine-to-machine authorization",
            "documentation": "The following example gets an access token for the app client 1example23456789 with the custom scope solar-system-data/asteroids.add.",
            "input": {
              "ClientId": "1example23456789",
              "Secret": "exampleClientSecret123EXAMPLE",
              "Scopes": [
                "solar-system-data/asteroids.add"
              ]
            },
            "output": {
              "ClientAuthenticationResult": {
                "AccessToken": "eyJra456defEXAMPLE",
                "ExpiresIn": 3600,
                "TokenType": "Bearer"
              }
            }
          }
```

### `GetDerivedToken`

- Exchanges an existing token for a new token that is scoped and audience-bound for a specific downstream service, following the OAuth 2.0 Token Exchange grant type. For more information about the OAuth 2.0 Token Exchange grant type, see [RFC 8693 - OAuth 2.0 Token Exchange](https://tools.ietf.org/html/rfc8693) on the IETF website. Present a `SubjectToken`, the credential that you already hold, to receive a new token appropriate for calling a specific resource server or audience.<br>If you also present an `ActorToken` that identifies an intermediary service, the issued token carries an `act` claim that identifies the intermediary, and downstream services can distinguish a user acting directly from an intermediary acting on the user's behalf. If you don't present an `ActorToken`, the issued token appears as if the user acted directly.<br>To use this operation, you must have IAM credentials, or you must present the requesting app client's `ClientId` and, if the client has a secret, `ClientSecret`, in the request.<br>The requesting app client must have `ALLOW_TOKEN_EXCHANGE_IMPERSONATION` or `ALLOW_TOKEN_EXCHANGE_DELEGATION` in its `ExplicitAuthFlows` (depending on whether you include an `ActorToken`), or the request fails.
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetDerivedToken`
- CLI: `aws cognito-idp get-derived-token`
- boto3: `get_derived_token` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetDerivedToken`

Request (`GetDerivedTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..128; pattern `^[\w+]+$`; sensitive | The ID of the app client that requests the token exchange. |
| `ClientSecret` | string | no | length 24..64; pattern `^[\w+]+$`; sensitive | The client secret of the requested app client, if the client has a secret. |
| `SubjectToken` | string | yes | length 0..131072; pattern `^[A-Za-z0-9-_+/=.]+$`; sensitive | The token that you want to exchange for a new token. This is the credential that represents the identity of the party on behalf of whom the request is being made. If you use a Amazon Cognito token, use one that belongs to the user pool of the app client that you use to make the request. |
| `SubjectTokenType` | [TokenTypeIdentifierType](shapes-2.md#tokentypeidentifiertype) | yes |  | The type of the `SubjectToken` that you want to exchange. Valid values:<br>- `ACCESS_TOKEN` – The subject token is an access token.<br>- `ID_TOKEN` – The subject token is an ID token.<br>- `SAML2` – The subject token is a SAML 2.0 assertion. |
| `SubjectTokenProviderName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the third-party identity provider that issued the `SubjectToken`, if the subject token isn't a Amazon Cognito token. Provide this value when your `SubjectToken` came from a SAML or OIDC provider that you registered with your user pool, so that Amazon Cognito can validate it against that provider's configuration. Omit this parameter for a Amazon Cognito ID or access token. |
| `ActorToken` | string | no | length 0..131072; pattern `^[A-Za-z0-9-_+/=.]+$`; sensitive | A token that identifies the intermediary service that is exchanging the token on behalf of the user. When you provide an `ActorToken`, the token that Amazon Cognito issues carries an `act` claim that identifies the intermediary, so that downstream services can distinguish a user acting directly from an intermediary acting on the user's behalf. This token is subject to the same user pool restriction as `SubjectToken`. |
| `ActorTokenType` | [TokenTypeIdentifierType](shapes-2.md#tokentypeidentifiertype) | no |  | The type of the `ActorToken` that you provide. Required when you provide an `ActorToken`. Valid values:<br>- `ACCESS_TOKEN` – The actor token is an access token.<br>- `ID_TOKEN` – The actor token is an ID token.<br>- `SAML2` – The actor token is a SAML 2.0 assertion. |
| `ActorTokenProviderName` | string | no | length 1..32; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\p{Z}]+$` | The name of the third-party identity provider that issued the `ActorToken`, if the actor token isn't a Amazon Cognito token. |
| `Scopes` | list<string> | no | length 0..50 | The scopes that you want the new token to have. Amazon Cognito issues a token with the intersection of these requested scopes, the scopes of your `SubjectToken`, and the scopes that are allowed for the requesting app client. If you don't specify any scopes, Amazon Cognito issues a token with the same scopes as your `SubjectToken`. |
| `Audiences` | list<string> | no | length 0..1 | The logical name of the target service where you intend to use the issued token. You can't request both `Audiences` and `Resources` in the same request. |
| `Resources` | list<string> | no | length 0..1 | The identifier of a resource server in your user pool where you intend to use the issued token. You can't request both `Resources` and `Audiences` in the same request. |
| `RequestedTokenType` | [IssuedTokenTypeIdentifierType](shapes-1.md#issuedtokentypeidentifiertype) | no |  | The type of token that you want Amazon Cognito to issue. Valid values:<br>- `ACCESS_TOKEN` – Issues an access token.<br>- `ID_TOKEN` – Issues an ID token.<br>Amazon Cognito can't issue a SAML assertion, so `SAML2` isn't a valid value for this parameter. |

Response (`GetDerivedTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IssuedToken` | string | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | The token that Amazon Cognito issued in response to the token exchange request. |
| `IssuedTokenType` | [IssuedTokenTypeIdentifierType](shapes-1.md#issuedtokentypeidentifiertype) |  | The type of the token in the `IssuedToken` parameter. Valid values:<br>- `ACCESS_TOKEN` – The issued token is an access token.<br>- `ID_TOKEN` – The issued token is an ID token. |
| `TokenType` | [OAuthTokenTypeType](shapes-1.md#oauthtokentypetype) |  | The type of the issued token. For example, `Bearer`. |
| `ExpiresIn` | integer | model default `0` | The number of seconds until the issued token expires. |
| `Scopes` | list<string> | length 0..50 | The scopes that Amazon Cognito granted in the issued token. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidLambdaResponseException`](shapes-1.md#invalidlambdaresponseexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnexpectedLambdaException`](shapes-2.md#unexpectedlambdaexception), [`UserLambdaValidationException`](shapes-2.md#userlambdavalidationexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetDevice`

- Given a device key, returns information about a remembered device for the current user. For more information about device authentication, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html).<br>Authorize this action with a signed-in user's access token. It must include the scope `aws.cognito.signin.user.admin`.<br>Note:<br>Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetDevice`
- CLI: `aws cognito-idp get-device`
- boto3: `get_device` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetDevice`

Request (`GetDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceKey` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-f-]+$` | The key of the device that you want to get information about. |
| `AccessToken` | string | no | pattern `^[A-Za-z0-9-_=.]+$`; sensitive | A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for `aws.cognito.signin.user.admin`. |

Response (`GetDeviceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Device` | [DeviceType](shapes-1.md#devicetype) |  | Details of the requested device. Includes device information, last-accessed and created dates, and the device key. |

Errors: [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidUserPoolConfigurationException`](shapes-1.md#invaliduserpoolconfigurationexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`PasswordResetRequiredException`](shapes-1.md#passwordresetrequiredexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UserNotConfirmedException`](shapes-2.md#usernotconfirmedexception), [`UserNotFoundException`](shapes-2.md#usernotfoundexception)

### `GetGroup`

- Given a user pool ID and a group name, returns information about the user group.<br>For more information about user pool groups, see [Adding groups to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html).<br>Note:<br>Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.<br>Learn more<br>- [Signing Amazon Web Services API Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-signing.html)<br>- [Using the Amazon Cognito user pools API and user pool endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pools-API-operations.html)
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetGroup`
- CLI: `aws cognito-idp get-group`
- boto3: `get_group` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetGroup`

Request (`GetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | The name of the group that you want to get information about. |
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool that contains the group that you want to query. |

Response (`GetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Group` | [GroupType](shapes-1.md#grouptype) |  | A container for the requested group. Includes description, precedence, and IAM role values. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`OperationNotEnabledException`](shapes-1.md#operationnotenabledexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetIdentityProviderByIdentifier`

- Given the identifier of an identity provider (IdP), for example `examplecorp`, returns information about the user pool configuration for that IdP. For more information about IdPs, see [Third-party IdP sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html).
- HTTP: `POST /` with `X-Amz-Target: AWSCognitoIdentityProviderService.GetIdentityProviderByIdentifier`
- CLI: `aws cognito-idp get-identity-provider-by-identifier`
- boto3: `get_identity_provider_by_identifier` (client `cognito-idp`)
- IAM actions: `cognito-idp:GetIdentityProviderByIdentifier`

Request (`GetIdentityProviderByIdentifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolId` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | The ID of the user pool where you want to get information about the IdP. |
| `IdpIdentifier` | string | yes | length 1..40; pattern `^[\w\s+=.@-]+$` | The identifier that you assigned to your user pool. The identifier is an alternative name for an IdP that is distinct from the IdP name. For example, an IdP with a name of `MyIdP` might have an identifier of the email domain `example.com`. |

Response (`GetIdentityProviderByIdentifierResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityProvider` | [IdentityProviderType](shapes-1.md#identityprovidertype) |  | The configuration of the IdP in your user pool. Includes additional identifiers, the IdP name and type, and trust-relationship details like the issuer URL. |

Errors: [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/cognito-idp/2016-04-18/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `DeleteManagedLoginBranding` says "with before you delete the style"; the Amazon Cognito user pools API Reference (DeleteManagedLoginBranding) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DeleteManagedLoginBranding.html, retrieved 2026-12-26) states "Remove the additional assignments with DisassociateManagedLoginBranding before you delete the style."; the model text drops the operation name there; the API Reference page of this operation names `DisassociateManagedLoginBranding`. The table keeps the model text.
- Source inconsistency: the model documentation of `DeleteTerms` says "with before you delete the documents"; the Amazon Cognito user pools API Reference (DeleteTerms) (https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DeleteTerms.html, retrieved 2026-12-26) states "Remove the additional assignments with DisassociateTerms before you delete the documents."; the model text drops the operation name there; the API Reference page of this operation names `DisassociateTerms`. The table keeps the model text.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
