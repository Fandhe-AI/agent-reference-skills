---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sts/service/2011-06-15/sts-2011-06-15.json
---

# AWS Security Token Service operations (sts)

## Signature / Usage

Operations of `sts` (sdkId `STS`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssumeRole`

- Returns a set of temporary security credentials that you can use to access Amazon Web Services resources. These temporary credentials consist of an access key ID, a secret access key, and a security token. Typically, you use `AssumeRole` within your account or for cross-account access. For a comparison of `AssumeRole` with other API operations that produce temporary credentials, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) and [Compare STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html) in the IAM User Guide.<br>Permissions<br>The temporary security credentials created by `AssumeRole` can be used to make API calls to any Amazon Web Services service with the following exception: You cannot call the Amazon Web Services STS `GetFederationToken` or `GetSessionToken` API operations.<br>(Optional) You can pass inline or managed session policies to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>When you create a role, you create two policies: a role trust policy that specifies who can assume the role, and a permissions policy that specifies what can be done with the role. You specify the trusted principal that is allowed to assume the role in the role trust policy.<br>To assume a role from a different account, your Amazon Web Services account must be trusted by the role. The trust relationship is defined in the role's trust policy when the role is created. That trust policy states which accounts are allowed to delegate that access to users in the account.<br>A user who wants to access a role in a different account must also have permissions that are delegated from the account administrator. The administrator must attach a policy that allows the user to call `AssumeRole` for the ARN of the role in the other account.<br>To allow a user to assume a role in the same account, you can do either of the following:<br>- Attach a policy to the user that allows the user to call `AssumeRole` (as long as the role's trust policy trusts the account).<br>- Add the user as a principal directly in the role's trust policy.<br>You can do either because the role’s trust policy acts as an IAM resource-based policy. When a resource-based policy grants access to a principal in the same account, no additional identity-based policy is required. For more information about trust policies and resource-based policies, see [IAM Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the IAM User Guide.<br>Tags<br>(Optional) You can pass tag key-value pairs to your session. These tags are called session tags. For more information about session tags, see [Passing Session Tags in STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) in the IAM User Guide.<br>An administrator must grant you the permissions necessary to pass session tags. The administrator can also create granular permissions to allow you to pass only specific session tags. For more information, see [Tutorial: Using Tags for Attribute-Based Access Control](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_attribute-based-access-control.html) in the IAM User Guide.<br>You can set the session tags as transitive. Transitive tags persist during role chaining. For more information, see [Chaining Roles with Session Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_role-chaining) in the IAM User Guide.<br>Using MFA with AssumeRole<br>(Optional) You can include multi-factor authentication (MFA) information when you call `AssumeRole`. This is useful for cross-account scenarios to ensure that the user that assumes the role has been authenticated with an Amazon Web Services MFA device. In that scenario, the trust policy of the role being assumed includes a condition that tests for MFA authentication. If the caller does not include valid MFA information, the request to assume the role is denied. The condition in a trust policy that tests for MFA authentication might look like the following example.<br>`"Condition": {"Bool": {"aws:MultiFactorAuthPresent": true}}`<br>For more information, see [Configuring MFA-Protected API Access](https://docs.aws.amazon.com/IAM/latest/UserGuide/MFAProtectedAPI.html) in the IAM User Guide guide.<br>To use MFA with `AssumeRole`, you pass values for the `SerialNumber` and `TokenCode` parameters. The `SerialNumber` value identifies the user's hardware or virtual MFA device. The `TokenCode` is the time-based one-time password (TOTP) that the MFA device produces.
- HTTP: `POST /` with `Action=AssumeRole`
- CLI: `aws sts assume-role`
- boto3: `assume_role` (client `sts`)
- IAM actions: `sts:AssumeRole`, `sts:SetContext`, `sts:SetSourceIdentity`, `sts:TagSession`

Request (`AssumeRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the role to assume. |
| `RoleSessionName` | string | yes | length 2..64; pattern `^[\w+=,.@-]*$` | An identifier for the assumed role session.<br>Use the role session name to uniquely identify a session when the same role is assumed by different principals or for different reasons. In cross-account scenarios, the role session name is visible to, and can be logged by the account that owns the role. The role session name is also used in the ARN of the assumed role principal. This means that subsequent cross-account API requests that use the temporary security credentials will expose the role session name to the external account in their CloudTrail logs.<br>For security purposes, administrators can view this field in [CloudTrail logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds) to help identify who performed an action in Amazon Web Services. Your administrator might require that you specify your user name as the session name when you assume the role. For more information, see [`sts:RoleSessionName`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_rolesessionname).<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: +=,.@- |
| `PolicyArns` | list<[PolicyDescriptorType](shapes-1.md#policydescriptortype)> | no |  | The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as managed session policies. The policies must exist in the same account as the role.<br>This parameter is optional. You can provide up to 10 managed policy ARNs. However, the plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide. |
| `Policy` | string | no | length 1..; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | An IAM policy in JSON format that you want to use as an inline session policy.<br>This parameter is optional. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters.<br>For more information about role session permissions, see [Session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session). |
| `DurationSeconds` | integer | no | range 900..43200 | The duration, in seconds, of the role session. The value specified can range from 900 seconds (15 minutes) up to the maximum session duration set for the role. The maximum session duration setting can have a value from 1 hour to 12 hours. If you specify a value higher than this setting or the administrator setting (whichever is lower), the operation fails. For example, if you specify a session duration of 12 hours, but your administrator set the maximum session duration to 6 hours, your operation fails.<br>Role chaining limits your Amazon Web Services CLI or Amazon Web Services API role session to a maximum of one hour. When you use the `AssumeRole` API operation to assume a role, you can specify the duration of your role session with the `DurationSeconds` parameter. You can specify a parameter value of up to 43200 seconds (12 hours), depending on the maximum session duration setting for your role. However, if you assume a role using role chaining and provide a `DurationSeconds` parameter value greater than one hour, the operation fails. To learn how to view the maximum value for your role, see [Update the maximum session duration for a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-settings.html#id_roles_update-session-duration).<br>By default, the value is set to `3600` seconds.<br>Note:<br>The `DurationSeconds` parameter is separate from the duration of a console session that you might request using the returned credentials. The request to the federation endpoint for a console sign-in token takes a `SessionDuration` parameter that specifies the maximum length of the console session. For more information, see [Creating a URL that Enables Federated Users to Access the Amazon Web Services Management Console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of session tags that you want to pass. Each session tag consists of a key name and an associated value. For more information about session tags, see [Tagging Amazon Web Services STS Sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) in the IAM User Guide.<br>This parameter is optional. You can pass up to 50 session tags. The plaintext session tag keys can’t exceed 128 characters, and the values can’t exceed 256 characters. For these and additional limits, see [IAM and STS Character Limits](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-limits.html#reference_iam-limits-entity-length) in the IAM User Guide.<br>You can pass a session tag with the same key as a tag that is already attached to the role. When you do, session tags override a role tag with the same key.<br>Tag key–value pairs are not case sensitive, but case is preserved. This means that you cannot have separate `Department` and `department` tag keys. Assume that the role has the `Department`=`Marketing` tag and you pass the `department`=`engineering` session tag. `Department` and `department` are not saved as separate tags, and the session tag passed in the request takes precedence over the role tag.<br>Additionally, if you used temporary credentials to perform this operation, the new session inherits any transitive session tags from the calling session. If you pass a session tag with the same key as an inherited tag, the operation fails. To view the inherited tags for a session, see the CloudTrail logs. For more information, see [Viewing Session Tags in CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_ctlogs) in the IAM User Guide. |
| `TransitiveTagKeys` | list<string> | no | length 0..50 | A list of keys for session tags that you want to set as transitive. If you set a tag key as transitive, the corresponding key and value passes to subsequent sessions in a role chain. For more information, see [Chaining Roles with Session Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_role-chaining) in the IAM User Guide.<br>This parameter is optional. The transitive status of a session tag does not impact its packed binary size.<br>If you choose not to specify a transitive tag key, then no tags are passed from this session to any subsequent sessions. |
| `ExternalId` | string | no | length 2..1224; pattern `^[\w+=,.@:\/-]*$` | A unique identifier that might be required when you assume a role in another account. If the administrator of the account to which the role belongs provided you with an external ID, then provide that value in the `ExternalId` parameter. This value can be any string, such as a passphrase or account number. A cross-account role is usually set up to trust everyone in an account. Therefore, the administrator of the trusting account might send an external ID to the administrator of the trusted account. That way, only someone with the ID can assume the role, rather than everyone in the account. For more information about the external ID, see [How to Use an External ID When Granting Access to Your Amazon Web Services Resources to a Third Party](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html) in the IAM User Guide.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: +=,.@:\/- |
| `SerialNumber` | string | no | length 9..256; pattern `^[\w+=/:,.@-]*$` | The identification number of the MFA device that is associated with the user who is making the `AssumeRole` call. Specify this value if the trust policy of the role being assumed includes a condition that requires MFA authentication. The value is either the serial number for a hardware device (such as `GAHT12345678`) or an Amazon Resource Name (ARN) for a virtual device (such as `arn:aws:iam::123456789012:mfa/user`).<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: +=/:,.@- |
| `TokenCode` | string | no | length 6..6; pattern `^[\d]*$` | The value provided by the MFA device, if the trust policy of the role being assumed requires MFA. (In other words, if the policy includes a condition that tests for MFA). If the role being assumed requires MFA and if the `TokenCode` value is missing or expired, the `AssumeRole` call returns an "access denied" error.<br>The format for this parameter, as described by its regex pattern, is a sequence of six numeric digits. |
| `SourceIdentity` | string | no | length 2..256; pattern `^[\w+=,.@-]*$` | The source identity specified by the principal that is calling the `AssumeRole` operation. The source identity value persists across [chained role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining) sessions.<br>You can require users to specify a source identity when they assume a role. You do this by using the [`sts:SourceIdentity`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourceidentity) condition key in a role trust policy. You can use source identity information in CloudTrail logs to determine who took actions with a role. You can use the `aws:SourceIdentity` condition key to further control access to Amazon Web Services resources based on the value of source identity. For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html) in the IAM User Guide.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: +=,.@-. You cannot use a value that begins with the text `aws:`. This prefix is reserved for Amazon Web Services internal use. |
| `ProvidedContexts` | list<[ProvidedContext](shapes-1.md#providedcontext)> | no | length 1..5 | A list of previously acquired trusted context assertions in the format of a JSON array. The trusted context assertion is signed and encrypted by Amazon Web Services STS.<br>The following is an example of a `ProvidedContext` value that includes a single trusted context assertion and the ARN of the context provider from which the trusted context assertion was generated.<br>`[{"ProviderArn":"arn:aws:iam::aws:contextProvider/IdentityCenter","ContextAssertion":"trusted-context-assertion"}]` |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |

Response (`AssumeRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials, which include an access key ID, a secret access key, and a security (or session) token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `AssumedRoleUser` | [AssumedRoleUser](shapes-1.md#assumedroleuser) |  | The Amazon Resource Name (ARN) and the assumed role ID, which are identifiers that you can use to refer to the resulting temporary security credentials. For example, you can reference these credentials as a principal in a resource-based policy by using the ARN or assumed role ID. The ARN and ID include the `RoleSessionName` that you specified when you called `AssumeRole`. |
| `PackedPolicySize` | integer | range 0..; deprecated: Deprecated. Replaced by SessionTokenUtilization. | The percentage (0-100) of the maximum allowed session token size that the returned session token consumes.<br>This field is deprecated. Use `SessionTokenUtilization` instead. |
| `SourceIdentity` | string | length 2..256; pattern `^[\w+=,.@-]*$` | The source identity specified by the principal that is calling the `AssumeRole` operation.<br>You can require users to specify a source identity when they assume a role. You do this by using the `sts:SourceIdentity` condition key in a role trust policy. You can use source identity information in CloudTrail logs to determine who took actions with a role. You can use the `aws:SourceIdentity` condition key to further control access to Amazon Web Services resources based on the value of source identity. For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html) in the IAM User Guide.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@- |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |

Errors: [`ExpiredTokenException`](shapes-1.md#expiredtokenexception), [`InvalidContextAssertionException`](shapes-1.md#invalidcontextassertionexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PackedPolicyTooLargeException`](shapes-1.md#packedpolicytoolargeexception), [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

Example from the model (`smithy.api#examples` of `AssumeRole`, lines 2667-2707 of the model file, verbatim): To assume a role

```json
          {
            "title": "To assume a role",
            "documentation": "",
            "input": {
              "RoleArn": "arn:aws:iam::123456789012:role/demo",
              "RoleSessionName": "testAssumeRoleSession",
              "Policy": "escaped-JSON-IAM-POLICY",
              "Tags": [
                {
                  "Key": "Project",
                  "Value": "Unicorn"
                },
                {
                  "Key": "Team",
                  "Value": "Automation"
                },
                {
                  "Key": "Cost-Center",
                  "Value": "12345"
                }
              ],
              "TransitiveTagKeys": [
                "Project",
                "Cost-Center"
              ],
              "ExternalId": "123ABC"
            },
            "output": {
              "Credentials": {
                "SessionToken": "AQoDYXdzEPT//////////wEXAMPLEtc764bNrC9SAPBSM22wDOk4x4HIZ8j4FZTwdQWLWsKWHGBuFqwAeMicRXmxfpSPfIeoIYRqTflfKD8YUuwthAx7mSEI/qkPpKPi/kMcGdQrmGdeehM4IC1NtBmUpp2wUE8phUZampKsburEDy0KPkyQDYwT7WZ0wq5VSXDvp75YU9HFvlRd8Tx6q6fE8YQcHNVXAkiY9q6d+xo0rKwT38xVqr7ZD0u0iPPkUL64lIZbqBAz+scqKmlzm8FDrypNC9Yjc8fPOLn9FX9KSYvKTr4rvx3iSIlTJabIQwj2ICCR/oLxBA==",
                "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
                "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzEXAMPLEKEY",
                "Expiration": "2011-07-15T23:28:33.359Z"
              },
              "AssumedRoleUser": {
                "Arn": "arn:aws:sts::123456789012:assumed-role/demo/Bob",
                "AssumedRoleId": "ARO123EXAMPLE123:Bob"
              },
              "PackedPolicySize": 8
            }
          }
```

### `AssumeRoleWithSAML`

- Returns a set of temporary security credentials for users who have been authenticated via a SAML authentication response. This operation provides a mechanism for tying an enterprise identity store or directory to role-based Amazon Web Services access without user-specific credentials or configuration. For a comparison of `AssumeRoleWithSAML` with the other API operations that produce temporary credentials, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) and [Compare STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html) in the IAM User Guide.<br>The temporary security credentials returned by this operation consist of an access key ID, a secret access key, and a security token. Applications can use these temporary security credentials to sign calls to Amazon Web Services services.<br>Note:<br>AssumeRoleWithSAML will not work on IAM Identity Center managed roles. These roles' names start with `AWSReservedSSO_`.<br>Session Duration<br>By default, the temporary security credentials created by `AssumeRoleWithSAML` last for one hour. However, you can use the optional `DurationSeconds` parameter to specify the duration of your session. Your role session lasts for the duration that you specify, or until the time specified in the SAML authentication response's `SessionNotOnOrAfter` value, whichever is shorter. You can provide a `DurationSeconds` value from 900 seconds (15 minutes) up to the maximum session duration setting for the role. This setting can have a value from 1 hour to 12 hours. To learn how to view the maximum value for your role, see [View the Maximum Session Duration Setting for a Role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html#id_roles_use_view-role-max-session) in the IAM User Guide. The maximum session duration limit applies when you use the `AssumeRole*` API operations or the `assume-role*` CLI commands. However the limit does not apply when you use those operations to create a console URL. For more information, see [Using IAM Roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html) in the IAM User Guide.<br>Note:<br>[Role chaining](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#iam-term-role-chaining) limits your CLI or Amazon Web Services API role session to a maximum of one hour. When you use the `AssumeRole` API operation to assume a role, you can specify the duration of your role session with the `DurationSeconds` parameter. You can specify a parameter value of up to 43200 seconds (12 hours), depending on the maximum session duration setting for your role. However, if you assume a role using role chaining and provide a `DurationSeconds` parameter value greater than one hour, the operation fails.<br>Permissions<br>The temporary security credentials created by `AssumeRoleWithSAML` can be used to make API calls to any Amazon Web Services service with the following exception: you cannot call the STS `GetFederationToken` or `GetSessionToken` API operations.<br>(Optional) You can pass inline or managed [session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>Calling `AssumeRoleWithSAML` does not require the use of Amazon Web Services security credentials. The identity of the caller is validated by using keys in the metadata document that is uploaded for the SAML provider entity for your identity provider.<br>Important:<br>Calling `AssumeRoleWithSAML` can result in an entry in your CloudTrail logs. The entry includes the value in the `NameID` element of the SAML assertion. We recommend that you use a `NameIDType` that is not associated with any personally identifiable information (PII). For example, you could instead use the persistent identifier (`urn:oasis:names:tc:SAML:2.0:nameid-format:persistent`).<br>Tags<br>(Optional) You can configure your IdP to pass attributes into your SAML assertion as session tags. Each session tag consists of a key name and an associated value. For more information about session tags, see [Passing Session Tags in STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) in the IAM User Guide.<br>You can pass up to 50 session tags. The plaintext session tag keys can’t exceed 128 characters and the values can’t exceed 256 characters. For these and additional limits, see [IAM and STS Character Limits](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-limits.html#reference_iam-limits-entity-length) in the IAM User Guide.<br>You can pass a session tag with the same key as a tag that is attached to the role. When you do, session tags override the role's tags with the same key.<br>An administrator must grant you the permissions necessary to pass session tags. The administrator can also create granular permissions to allow you to pass only specific session tags. For more information, see [Tutorial: Using Tags for Attribute-Based Access Control](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_attribute-based-access-control.html) in the IAM User Guide.<br>You can set the session tags as transitive. Transitive tags persist during role chaining. For more information, see [Chaining Roles with Session Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_role-chaining) in the IAM User Guide.<br>SAML Configuration<br>Before your application can call `AssumeRoleWithSAML`, you must configure your SAML identity provider (IdP) to issue the claims required by Amazon Web Services. Additionally, you must use Identity and Access Management (IAM) to create a SAML provider entity in your Amazon Web Services account that represents your identity provider. You must also create an IAM role that specifies this SAML provider in its trust policy.<br>For more information, see the following resources:<br>- [About SAML 2.0-based Federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html) in the IAM User Guide.<br>- [Creating SAML Identity Providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml.html) in the IAM User Guide.<br>- [Configuring a Relying Party and Claims](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_relying-party.html) in the IAM User Guide.<br>- [Creating a Role for SAML 2.0 Federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp_saml.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=AssumeRoleWithSAML`
- CLI: `aws sts assume-role-with-saml`
- boto3: `assume_role_with_saml` (client `sts`)
- IAM actions: `sts:AssumeRoleWithSAML`

Request (`AssumeRoleWithSAMLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the role that the caller is assuming. |
| `PrincipalArn` | string | yes | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the SAML provider in IAM that describes the IdP. |
| `SAMLAssertion` | string | yes | length 4..100000; sensitive | The base64 encoded SAML authentication response provided by the IdP.<br>For more information, see [Configuring a Relying Party and Adding Claims](https://docs.aws.amazon.com/IAM/latest/UserGuide/create-role-saml-IdP-tasks.html) in the IAM User Guide. |
| `PolicyArns` | list<[PolicyDescriptorType](shapes-1.md#policydescriptortype)> | no |  | The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as managed session policies. The policies must exist in the same account as the role.<br>This parameter is optional. You can provide up to 10 managed policy ARNs. However, the plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide. |
| `Policy` | string | no | length 1..2048; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | An IAM policy in JSON format that you want to use as an inline session policy.<br>This parameter is optional. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters.<br>For more information about role session permissions, see [Session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session). |
| `DurationSeconds` | integer | no | range 900..43200 | The duration, in seconds, of the role session. Your role session lasts for the duration that you specify for the `DurationSeconds` parameter, or until the time specified in the SAML authentication response's `SessionNotOnOrAfter` value, whichever is shorter. You can provide a `DurationSeconds` value from 900 seconds (15 minutes) up to the maximum session duration setting for the role. This setting can have a value from 1 hour to 12 hours. If you specify a value higher than this setting, the operation fails. For example, if you specify a session duration of 12 hours, but your administrator set the maximum session duration to 6 hours, your operation fails. To learn how to view the maximum value for your role, see [View the Maximum Session Duration Setting for a Role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html#id_roles_use_view-role-max-session) in the IAM User Guide.<br>By default, the value is set to `3600` seconds.<br>Note:<br>The `DurationSeconds` parameter is separate from the duration of a console session that you might request using the returned credentials. The request to the federation endpoint for a console sign-in token takes a `SessionDuration` parameter that specifies the maximum length of the console session. For more information, see [Creating a URL that Enables Federated Users to Access the Amazon Web Services Management Console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html) in the IAM User Guide. |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |

Response (`AssumeRoleWithSAMLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials, which include an access key ID, a secret access key, and a security (or session) token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `AssumedRoleUser` | [AssumedRoleUser](shapes-1.md#assumedroleuser) |  | The identifiers for the temporary security credentials that the operation returns. |
| `PackedPolicySize` | integer | range 0..; deprecated: Deprecated. Replaced by SessionTokenUtilization. | The percentage (0-100) of the maximum allowed session token size that the returned session token consumes.<br>This field is deprecated. Use `SessionTokenUtilization` instead. |
| `Subject` | string |  | The value of the `NameID` element in the `Subject` element of the SAML assertion.<br>This is not the trusted identity propagation subject (`aws:OriginIdentity/Subject`). When the session carries trusted identity propagation context, that value is returned in `TrustedIdentityPropagationContext`. |
| `SubjectType` | string |  | The format of the name ID, as defined by the `Format` attribute in the `NameID` element of the SAML assertion. Typical examples of the format are `transient` or `persistent`.<br>If the format includes the prefix `urn:oasis:names:tc:SAML:2.0:nameid-format`, that prefix is removed. For example, `urn:oasis:names:tc:SAML:2.0:nameid-format:transient` is returned as `transient`. If the format includes any other prefix, the format is returned with no modifications.<br>This is not the trusted identity propagation subject type (`aws:OriginIdentity/SubjectType`). When the session carries trusted identity propagation context, that value is returned in `TrustedIdentityPropagationContext`. |
| `Issuer` | string |  | The value of the `Issuer` element of the SAML assertion.<br>This is not the trusted identity propagation issuer (`aws:OriginIdentity/Issuer`). When the session carries trusted identity propagation context, that value is returned in `TrustedIdentityPropagationContext`. |
| `Audience` | string |  | The value of the `Recipient` attribute of the `SubjectConfirmationData` element of the SAML assertion. |
| `NameQualifier` | string |  | A hash value based on the concatenation of the following:<br>- The `Issuer` response value.<br>- The Amazon Web Services account ID.<br>- The friendly name (the last part of the ARN) of the SAML provider in IAM.<br>The combination of `NameQualifier` and `Subject` can be used to uniquely identify a user.<br>The following pseudocode shows how the hash value is calculated:<br>`BASE64 ( SHA1 ( "https://example.com/saml" + "123456789012" + "/MySAMLIdP" ) )` |
| `SourceIdentity` | string | length 2..256; pattern `^[\w+=,.@-]*$` | The value in the `SourceIdentity` attribute in the SAML assertion. The source identity value persists across [chained role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining) sessions.<br>You can require users to set a source identity value when they assume a role. You do this by using the `sts:SourceIdentity` condition key in a role trust policy. That way, actions that are taken with the role are associated with that user. After the source identity is set, the value cannot be changed. It is present in the request for all actions that are taken by the role and persists across [chained role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#id_roles_terms-and-concepts) sessions. You can configure your SAML identity provider to use an attribute associated with your users, like user name or email, as the source identity when calling `AssumeRoleWithSAML`. You do this by adding an attribute to the SAML assertion. For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html) in the IAM User Guide.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@- |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |
| `TrustedIdentityPropagationContext` | [TrustedIdentityPropagationContext](shapes-1.md#trustedidentitypropagationcontext) | sensitive | The trusted identity propagation context that Amazon Web Services STS set in the session from the SAML assertion, through the context provider attached to the SAML identity provider. It is present only when Amazon Web Services STS set such context in the session. It contains the `aws:OriginIdentity/Subject`, `aws:OriginIdentity/SubjectType`, `aws:OriginIdentity/Issuer` and `aws:OriginIdentity/FederatedProviderArn` keys and the `aws:TransactionContext/IdentityProvider/*` keys that Amazon Web Services STS set in the session. Other keys in the session, such as `aws:IdentityCenterInstanceArn` and `aws:IdentityStoreArn` for an identity provider with an Identity Center instance attached, are not returned.<br>Its `OriginIdentity` members share the names `Subject`, `SubjectType` and `Issuer` with members of this response but carry the trusted identity propagation values, which differ from the SAML assertion values.<br>It is not returned when the SAML assertion is encrypted, even though the session carries the context.<br>This element contains information about the end user. Do not log it. |

Errors: [`ExpiredTokenException`](shapes-1.md#expiredtokenexception), [`IDPRejectedClaimException`](shapes-1.md#idprejectedclaimexception), [`InvalidIdentityTokenException`](shapes-1.md#invalididentitytokenexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PackedPolicyTooLargeException`](shapes-1.md#packedpolicytoolargeexception), [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

Example from the model (`smithy.api#examples` of `AssumeRoleWithSAML`, lines 2871-2898 of the model file, verbatim): To assume a role using a SAML assertion

```json
          {
            "title": "To assume a role using a SAML assertion",
            "documentation": "",
            "input": {
              "RoleArn": "arn:aws:iam::123456789012:role/TestSaml",
              "PrincipalArn": "arn:aws:iam::123456789012:saml-provider/SAML-test",
              "SAMLAssertion": "VERYLONGENCODEDASSERTIONEXAMPLExzYW1sOkF1ZGllbmNlPmJsYW5rPC9zYW1sOkF1ZGllbmNlPjwvc2FtbDpBdWRpZW5jZVJlc3RyaWN0aW9uPjwvc2FtbDpDb25kaXRpb25zPjxzYW1sOlN1YmplY3Q+PHNhbWw6TmFtZUlEIEZvcm1hdD0idXJuOm9hc2lzOm5hbWVzOnRjOlNBTUw6Mi4wOm5hbWVpZC1mb3JtYXQ6dHJhbnNpZW50Ij5TYW1sRXhhbXBsZTwvc2FtbDpOYW1lSUQ+PHNhbWw6U3ViamVjdENvbmZpcm1hdGlvbiBNZXRob2Q9InVybjpvYXNpczpuYW1lczp0YzpTQU1MOjIuMDpjbTpiZWFyZXIiPjxzYW1sOlN1YmplY3RDb25maXJtYXRpb25EYXRhIE5vdE9uT3JBZnRlcj0iMjAxOS0xMS0wMVQyMDoyNTowNS4xNDVaIiBSZWNpcGllbnQ9Imh0dHBzOi8vc2lnbmluLmF3cy5hbWF6b24uY29tL3NhbWwiLz48L3NhbWw6U3ViamVjdENvbmZpcm1hdGlvbj48L3NhbWw6U3ViamVjdD48c2FtbDpBdXRoblN0YXRlbWVudCBBdXRoPD94bWwgdmpSZXNwb25zZT4=",
              "DurationSeconds": 3600
            },
            "output": {
              "Issuer": "https://integ.example.com/idp/shibboleth",
              "AssumedRoleUser": {
                "AssumedRoleId": "ARO456EXAMPLE789:TestSaml",
                "Arn": "arn:aws:sts::123456789012:assumed-role/TestSaml"
              },
              "Credentials": {
                "SecretAccessKey": "8P+SQvWIuLnKhh8d++jpw0nNmQRBZvNEXAMPLEKEY",
                "AccessKeyId": "ASIAV3ZUEFP6EXAMPLE",
                "SessionToken": "IQoJb3JpZ2luX2VjEOz////////////////////wEXAMPLEtMSJHMEUCIDoKK3JH9uGQE1z0sINr5M4jk+Na8KHDcCYRVjJCZEvOAiEA3OvJGtw1EcViOleS2vhs8VdCKFJQWPQrmGdeehM4IC1NtBmUpp2wUE8phUZampKsburEDy0KPkyQDYwT7WZ0wq5VSXDvp75YU9HFvlRd8Tx6q6fE8YQcHNVXAkiY9q6d+xo0rKwT38xVqr7ZD0u0iPPkUL64lIZbqBAz+scqKmlzm8FDrypNC9Yjc8fPOLn9FX9KSYvKTr4rvx3iSIlTJabIQwj2ICCR/oLxBA==",
                "Expiration": "2019-11-01T20:26:47Z"
              },
              "Audience": "https://signin.aws.amazon.com/saml",
              "SubjectType": "transient",
              "PackedPolicySize": 6,
              "NameQualifier": "SbdGOnUkh1i4+EXAMPLExL/jEvs=",
              "Subject": "SamlExample"
            }
          }
```

### `AssumeRoleWithWebIdentity`

- Returns a set of temporary security credentials for users who have been authenticated in a mobile or web application with a web identity provider. Example providers include the OAuth 2.0 providers Login with Amazon and Facebook, or any OpenID Connect-compatible identity provider such as Google or [Amazon Cognito federated identities](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-identity.html).<br>Note:<br>For mobile applications, we recommend that you use Amazon Cognito. You can use Amazon Cognito with the [Amazon Web Services SDK for iOS Developer Guide](http://aws.amazon.com/sdkforios/) and the [Amazon Web Services SDK for Android Developer Guide](http://aws.amazon.com/sdkforandroid/) to uniquely identify a user. You can also supply the user with a consistent identity throughout the lifetime of an application.<br>To learn more about Amazon Cognito, see [Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-identity.html) in Amazon Cognito Developer Guide.<br>Calling `AssumeRoleWithWebIdentity` does not require the use of Amazon Web Services security credentials. Therefore, you can distribute an application (for example, on mobile devices) that requests temporary security credentials without including long-term Amazon Web Services credentials in the application. You also don't need to deploy server-based proxy services that use long-term Amazon Web Services credentials. Instead, the identity of the caller is validated by using a token from the web identity provider. For a comparison of `AssumeRoleWithWebIdentity` with the other API operations that produce temporary credentials, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) and [Compare STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html) in the IAM User Guide.<br>The temporary security credentials returned by this API consist of an access key ID, a secret access key, and a security token. Applications can use these temporary security credentials to sign calls to Amazon Web Services service API operations.<br>Session Duration<br>By default, the temporary security credentials created by `AssumeRoleWithWebIdentity` last for one hour. However, you can use the optional `DurationSeconds` parameter to specify the duration of your session. You can provide a value from 900 seconds (15 minutes) up to the maximum session duration setting for the role. This setting can have a value from 1 hour to 12 hours. To learn how to view the maximum value for your role, see [Update the maximum session duration for a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-settings.html#id_roles_update-session-duration) in the IAM User Guide. The maximum session duration limit applies when you use the `AssumeRole*` API operations or the `assume-role*` CLI commands. However the limit does not apply when you use those operations to create a console URL. For more information, see [Using IAM Roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html) in the IAM User Guide.<br>Permissions<br>The temporary security credentials created by `AssumeRoleWithWebIdentity` can be used to make API calls to any Amazon Web Services service with the following exception: you cannot call the STS `GetFederationToken` or `GetSessionToken` API operations.<br>(Optional) You can pass inline or managed [session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>Tags<br>(Optional) You can configure your IdP to pass attributes into your web identity token as session tags. Each session tag consists of a key name and an associated value. For more information about session tags, see [Passing session tags using AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_adding-assume-role-idp) in the IAM User Guide.<br>You can pass up to 50 session tags. The plaintext session tag keys can’t exceed 128 characters and the values can’t exceed 256 characters. For these and additional limits, see [IAM and STS Character Limits](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-limits.html#reference_iam-limits-entity-length) in the IAM User Guide.<br>You can pass a session tag with the same key as a tag that is attached to the role. When you do, the session tag overrides the role tag with the same key.<br>An administrator must grant you the permissions necessary to pass session tags. The administrator can also create granular permissions to allow you to pass only specific session tags. For more information, see [Tutorial: Using Tags for Attribute-Based Access Control](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_attribute-based-access-control.html) in the IAM User Guide.<br>You can set the session tags as transitive. Transitive tags persist during role chaining. For more information, see [Chaining Roles with Session Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_role-chaining) in the IAM User Guide.<br>Identities<br>Before your application can call `AssumeRoleWithWebIdentity`, you must have an identity token from a supported identity provider and create a role that the application can assume. The role that your application assumes must trust the identity provider that is associated with the identity token. In other words, the identity provider must be specified in the role's trust policy.<br>Important:<br>Calling `AssumeRoleWithWebIdentity` can result in an entry in your CloudTrail logs. The entry includes the [Subject](http://openid.net/specs/openid-connect-core-1_0.html#Claims) of the provided web identity token. We recommend that you avoid using any personally identifiable information (PII) in this field. For example, you could instead use a GUID or a pairwise identifier, as [suggested in the OIDC specification](http://openid.net/specs/openid-connect-core-1_0.html#SubjectIDTypes).<br>For more information about how to use OIDC federation and the `AssumeRoleWithWebIdentity` API, see the following resources:<br>- [Using Web Identity Federation API Operations for Mobile Apps](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc_manual.html) and [Federation Through a Web-based Identity Provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_assumerolewithwebidentity).<br>- [Amazon Web Services SDK for iOS Developer Guide](http://aws.amazon.com/sdkforios/) and [Amazon Web Services SDK for Android Developer Guide](http://aws.amazon.com/sdkforandroid/). These toolkits contain sample apps that show how to invoke the identity providers. The toolkits then show how to use the information from these providers to get and use temporary security credentials.
- HTTP: `POST /` with `Action=AssumeRoleWithWebIdentity`
- CLI: `aws sts assume-role-with-web-identity`
- boto3: `assume_role_with_web_identity` (client `sts`)
- IAM actions: `sts:AssumeRoleWithWebIdentity`

Request (`AssumeRoleWithWebIdentityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the role that the caller is assuming.<br>Your identity provider can limit which roles you can assume, by including the `https://aws.amazon.com/roles` claim in the identity token. When the token carries that claim, the claim's list of role ARNs must include the value of this parameter. Otherwise, STS returns `InvalidIdentityToken`. When the token does not carry the claim, only the role's trust policy limits which roles you can assume.<br>When the claim authorizes the role, STS sets the [`sts:RoleAuthorizedByIdp`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#condition-keys-sts) condition key to `true` for the request. A role trust policy or a resource control policy can require that value. Requiring it means you can assume the role only when your provider named the role in the token.<br>Note:<br>Additional considerations apply to Amazon Cognito identity pools that assume [cross-account IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-cross-account-resource-access.html). The trust policies of these roles must accept the `cognito-identity.amazonaws.com` service principal and must contain the `cognito-identity.amazonaws.com:aud` condition key to restrict role assumption to users from your intended identity pools. A policy that trusts Amazon Cognito identity pools without this condition creates a risk that a user from an unintended identity pool can assume the role. For more information, see [Trust policies for IAM roles in Basic (Classic) authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html#trust-policies) in the Amazon Cognito Developer Guide. |
| `RoleSessionName` | string | no | length 2..64; pattern `^[\w+=,.@-]*$` | An identifier for the assumed role session. Typically, you pass the name or identifier that is associated with the user who is using your application. That way, the temporary security credentials that your application will use are associated with that user. This session name is included as part of the ARN and assumed role ID in the `AssumedRoleUser` response element.<br>Your identity provider can name the session instead, by including the `https://aws.amazon.com/role_session_name` claim in the identity token. When the token carries that claim, its value names the session; otherwise the `RoleSessionName` parameter names it. You must supply one or the other, and if you supply both they must match exactly, including letter case. STS returns `ValidationError` when the request omits the `RoleSessionName` parameter and the token carries no `role_session_name` claim, or when the two disagree.<br>The `role_session_name` claim must meet the same length and character constraints as the `RoleSessionName` parameter. STS returns `InvalidIdentityToken` when the claim falls outside them.<br>For security purposes, administrators can view this field in [CloudTrail logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds) to help identify who performed an action in Amazon Web Services. Your administrator might require that you specify your user name as the session name when you assume the role. For more information, see [`sts:RoleSessionName`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_rolesessionname).<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@- |
| `WebIdentityToken` | string | yes | length 4..20000; sensitive | The OAuth 2.0 access token or OpenID Connect ID token that is provided by the identity provider. Your application must get this token by authenticating the user who is using your application with a web identity provider before the application makes an `AssumeRoleWithWebIdentity` call. Timestamps in the token must be formatted as either an integer or a long integer. Tokens must be signed using either RSA keys (RS256, RS384, or RS512) or ECDSA keys (ES256, ES384, or ES512). |
| `ProviderId` | string | no | length 4..2048 | The fully qualified host component of the domain name of the OAuth 2.0 identity provider. Do not specify this value for an OpenID Connect identity provider.<br>Currently `www.amazon.com` and `graph.facebook.com` are the only supported identity providers for OAuth 2.0 access tokens. Do not include URL schemes and port numbers.<br>Do not specify this value for OpenID Connect ID tokens. |
| `PolicyArns` | list<[PolicyDescriptorType](shapes-1.md#policydescriptortype)> | no |  | The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as managed session policies. The policies must exist in the same account as the role.<br>This parameter is optional. You can provide up to 10 managed policy ARNs. However, the plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide. |
| `Policy` | string | no | length 1..2048; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | An IAM policy in JSON format that you want to use as an inline session policy.<br>This parameter is optional. Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the intersection of the role's identity-based policy and the session policies. You can use the role's temporary credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters.<br>For more information about role session permissions, see [Session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session). |
| `DurationSeconds` | integer | no | range 900..43200 | The duration, in seconds, of the role session. The value can range from 900 seconds (15 minutes) up to the maximum session duration setting for the role. This setting can have a value from 1 hour to 12 hours. If you specify a value higher than this setting, the operation fails. For example, if you specify a session duration of 12 hours, but your administrator set the maximum session duration to 6 hours, your operation fails. To learn how to view the maximum value for your role, see [View the Maximum Session Duration Setting for a Role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html#id_roles_use_view-role-max-session) in the IAM User Guide.<br>By default, the value is set to `3600` seconds.<br>Your identity provider can limit the session instead, by including the `https://aws.amazon.com/session_duration` claim in the identity token. When the token carries that claim, STS uses the lower of the claim and the duration the request asks for, so the `session_duration` claim can shorten a session but never lengthen one. Because this operation defaults to one hour, a claim above `3600` has no effect on a request that omits the `DurationSeconds` parameter.<br>The `session_duration` claim must be a whole number of seconds from 900 seconds (15 minutes) to 43200 seconds (12 hours), supplied either as a JSON number or as a numeric string. STS returns `InvalidIdentityToken` when the claim falls outside that range or is not a whole number.<br>Note:<br>The `DurationSeconds` parameter is separate from the duration of a console session that you might request using the returned credentials. The request to the federation endpoint for a console sign-in token takes a `SessionDuration` parameter that specifies the maximum length of the console session. For more information, see [Creating a URL that Enables Federated Users to Access the Amazon Web Services Management Console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html) in the IAM User Guide. |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |

Response (`AssumeRoleWithWebIdentityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials, which include an access key ID, a secret access key, and a security token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `SubjectFromWebIdentityToken` | string | length 6..255 | The unique user identifier that is returned by the identity provider. This identifier is associated with the `WebIdentityToken` that was submitted with the `AssumeRoleWithWebIdentity` call. The identifier is typically unique to the user and the application that acquired the `WebIdentityToken` (pairwise identifier). For OpenID Connect ID tokens, this field contains the value returned by the identity provider as the token's `sub` (Subject) claim. |
| `AssumedRoleUser` | [AssumedRoleUser](shapes-1.md#assumedroleuser) |  | The Amazon Resource Name (ARN) and the assumed role ID, which are identifiers that you can use to refer to the resulting temporary security credentials. For example, you can reference these credentials as a principal in a resource-based policy by using the ARN or assumed role ID. The ARN and ID include the `RoleSessionName` that you specified when you called `AssumeRole`. |
| `PackedPolicySize` | integer | range 0..; deprecated: Deprecated. Replaced by SessionTokenUtilization. | The percentage (0-100) of the maximum allowed session token size that the returned session token consumes.<br>This field is deprecated. Use `SessionTokenUtilization` instead. |
| `Provider` | string |  | The issuing authority of the web identity token presented. For OpenID Connect ID tokens, this contains the value of the `iss` field. For OAuth 2.0 access tokens, this contains the value of the `ProviderId` parameter that was passed in the `AssumeRoleWithWebIdentity` request. |
| `Audience` | string |  | The intended audience (also known as client ID) of the web identity token. This is traditionally the client identifier issued to the application that requested the web identity token. |
| `SourceIdentity` | string | length 2..256; pattern `^[\w+=,.@-]*$` | The value of the source identity that is returned in the JSON web token (JWT) from the identity provider.<br>You can require users to set a source identity value when they assume a role. You do this by using the `sts:SourceIdentity` condition key in a role trust policy. That way, actions that are taken with the role are associated with that user. After the source identity is set, the value cannot be changed. It is present in the request for all actions that are taken by the role and persists across [chained role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#id_roles_terms-and-concepts) sessions. You can configure your identity provider to use an attribute associated with your users, like user name or email, as the source identity when calling `AssumeRoleWithWebIdentity`. You do this by adding a claim to the JSON web token. To learn more about OIDC tokens and claims, see [Using Tokens with User Pools](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html) in the Amazon Cognito Developer Guide. For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html) in the IAM User Guide.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@- |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |
| `TrustedIdentityPropagationContext` | [TrustedIdentityPropagationContext](shapes-1.md#trustedidentitypropagationcontext) | sensitive | The trusted identity propagation context that Amazon Web Services STS set in the session from the web identity token, through the context provider attached to the OpenID Connect identity provider. It is present only when Amazon Web Services STS set such context in the session. It contains the `aws:OriginIdentity/Subject`, `aws:OriginIdentity/SubjectType`, `aws:OriginIdentity/Issuer` and `aws:OriginIdentity/FederatedProviderArn` keys and the `aws:TransactionContext/IdentityProvider/*` keys that Amazon Web Services STS set in the session. Other keys in the session, such as `aws:IdentityCenterInstanceArn` and `aws:IdentityStoreArn` for an identity provider with an Identity Center instance attached, are not returned.<br>This element contains information about the end user. Do not log it. |

Errors: [`ExpiredTokenException`](shapes-1.md#expiredtokenexception), [`IDPCommunicationErrorException`](shapes-1.md#idpcommunicationerrorexception), [`IDPRejectedClaimException`](shapes-1.md#idprejectedclaimexception), [`InvalidIdentityTokenException`](shapes-1.md#invalididentitytokenexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PackedPolicyTooLargeException`](shapes-1.md#packedpolicytoolargeexception), [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

### `AssumeRoot`

- Returns a set of short term credentials you can use to perform privileged tasks on a member account in your organization. You must use credentials from an Organizations management account or a delegated administrator account for IAM to call `AssumeRoot`. You cannot use root user credentials to make this call.<br>Before you can launch a privileged session, you must have centralized root access in your organization. For steps to enable this feature, see [Centralize root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) in the IAM User Guide.<br>Note:<br>The STS global endpoint is not supported for AssumeRoot. You must send this request to a Regional STS endpoint. For more information, see [Endpoints](https://docs.aws.amazon.com/STS/latest/APIReference/welcome.html#sts-endpoints).<br>You can track AssumeRoot in CloudTrail logs to determine what actions were performed in a session. For more information, see [Track privileged tasks in CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-track-privileged-tasks.html) in the IAM User Guide.<br>When granting access to privileged tasks you should only grant the necessary permissions required to perform that task. For more information, see [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html). In addition, you can use [service control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) (SCPs) to manage and limit permissions in your organization. See [General examples](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_general.html) in the Organizations User Guide for more information on SCPs.
- HTTP: `POST /` with `Action=AssumeRoot`
- CLI: `aws sts assume-root`
- boto3: `assume_root` (client `sts`)
- IAM actions: `sts:AssumeRoot`

Request (`AssumeRootRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetPrincipal` | string | yes | length 12..2048 | The member account principal ARN or account ID. |
| `TaskPolicyArn` | [PolicyDescriptorType](shapes-1.md#policydescriptortype) | yes |  | The identity based policy that scopes the session to the privileged tasks that can be performed. You must use one of following Amazon Web Services managed policies to scope root session actions:<br>- [IAMAuditRootUserCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-IAMAuditRootUserCredentials)<br>- [IAMCreateRootUserPassword](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-IAMCreateRootUserPassword)<br>- [IAMDeleteRootUserCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-IAMDeleteRootUserCredentials)<br>- [S3UnlockBucketPolicy](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-S3UnlockBucketPolicy)<br>- [SQSUnlockQueuePolicy](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-SQSUnlockQueuePolicy) |
| `DurationSeconds` | integer | no | range 0..900 | The duration, in seconds, of the privileged session. The value can range from 0 seconds up to the maximum session duration of 900 seconds (15 minutes). If you specify a value higher than this setting, the operation fails.<br>By default, the value is set to `900` seconds. |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |

Response (`AssumeRootResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials, which include an access key ID, a secret access key, and a security token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `SourceIdentity` | string | length 2..256; pattern `^[\w+=,.@-]*$` | The source identity specified by the principal that is calling the `AssumeRoot` operation.<br>You can use the `aws:SourceIdentity` condition key to control access based on the value of source identity. For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html) in the IAM User Guide.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@- |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |

Errors: [`ExpiredTokenException`](shapes-1.md#expiredtokenexception), [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

Example from the model (`smithy.api#examples` of `AssumeRoot`, lines 3240-3259 of the model file, verbatim): To launch a privileged session

```json
          {
            "title": "To launch a privileged session",
            "documentation": "The following command retrieves a set of short-term credentials you can use to unlock an S3 bucket for a member account by removing the bucket policy.",
            "input": {
              "TargetPrincipal": "111122223333",
              "TaskPolicyArn": {
                "arn": "arn:aws:iam::aws:policy/root-task/S3UnlockBucketPolicy"
              },
              "DurationSeconds": 900
            },
            "output": {
              "Credentials": {
                "SecretAccessKey": "9drTJvcXLB89EXAMPLELB8923FB892xMFI",
                "SessionToken": "AQoXdzELDDY//////////wEaoAK1wvxJY12r2IrDFT2IvAzTCn3zHoZ7YNtpiQLF0MqZye/qwjzP2iEXAMPLEbw/m3hsj8VBTkPORGvr9jM5sgP+w9IZWZnU+LWhmg+a5fDi2oTGUYcdg9uexQ4mtCHIHfi4citgqZTgco40Yqr4lIlo4V2b2Dyauk0eYFNebHtYlFVgAUj+7Indz3LU0aTWk1WKIjHmmMCIoTkyYp/k7kUG7moeEYKSitwQIi6Gjn+nyzM+PtoA3685ixzv0R7i5rjQi0YE0lf1oeie3bDiNHncmzosRM6SFiPzSvp6h/32xQuZsjcypmwsPSDtTPYcs0+YN/8BRi2/IcrxSpnWEXAMPLEXSDFTAQAM6Dl9zR0tXoybnlrZIwMLlMi1Kcgo5OytwU=",
                "Expiration": "2024-11-15T00:05:07Z",
                "AccessKeyId": "ASIAJEXAMPLEXEG2JICEA"
              },
              "SourceIdentity": "Alice"
            }
          }
```

### `DecodeAuthorizationMessage`

- Decodes additional information about the authorization status of a request from an encoded message returned in response to an Amazon Web Services request.<br>For example, if a user is not authorized to perform an operation that he or she has requested, the request returns a `Client.UnauthorizedOperation` response (an HTTP 403 response). Some Amazon Web Services operations additionally return an encoded message that can provide details about this authorization failure.<br>Note:<br>Only certain Amazon Web Services operations return an encoded authorization message. The documentation for an individual operation indicates whether that operation returns an encoded message in addition to returning an HTTP code.<br>The message is encoded because the details of the authorization status can contain privileged information that the user who requested the operation should not see. To decode an authorization status message, a user must be granted permissions through an IAM [policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) to request the `DecodeAuthorizationMessage` (`sts:DecodeAuthorizationMessage`) action.<br>The decoded message includes the following type of information:<br>- Whether the request was denied due to an explicit deny or due to the absence of an explicit allow. For more information, see [Determining Whether a Request is Allowed or Denied](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-denyallow) in the IAM User Guide.<br>- The principal who made the request.<br>- The requested action.<br>- The requested resource.<br>- The values of condition keys in the context of the user's request.
- HTTP: `POST /` with `Action=DecodeAuthorizationMessage`
- CLI: `aws sts decode-authorization-message`
- boto3: `decode_authorization_message` (client `sts`)
- IAM actions: `sts:DecodeAuthorizationMessage`

Request (`DecodeAuthorizationMessageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncodedMessage` | string | yes | length 1..10240 | The encoded message that was returned with the response. |

Response (`DecodeAuthorizationMessageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DecodedMessage` | string |  | The API returns a response with the decoded message. |

Errors: [`InvalidAuthorizationMessageException`](shapes-1.md#invalidauthorizationmessageexception)

Example from the model (`smithy.api#examples` of `DecodeAuthorizationMessage`, lines 3397-3406 of the model file, verbatim): To decode information about an authorization status of a request

```json
          {
            "title": "To decode information about an authorization status of a request",
            "documentation": "",
            "input": {
              "EncodedMessage": "<encoded-message>"
            },
            "output": {
              "DecodedMessage": "{\"allowed\": \"false\",\"explicitDeny\": \"false\",\"matchedStatements\": \"\",\"failures\": \"\",\"context\": {\"principal\": {\"id\": \"AIDACKCEVSQ6C2EXAMPLE\",\"name\": \"Bob\",\"arn\": \"arn:aws:iam::123456789012:user/Bob\"},\"action\": \"ec2:StopInstances\",\"resource\": \"arn:aws:ec2:us-east-1:123456789012:instance/i-dd01c9bd\",\"conditions\": [{\"item\": {\"key\": \"ec2:Tenancy\",\"values\": [\"default\"]},{\"item\": {\"key\": \"ec2:ResourceTag/elasticbeanstalk:environment-name\",\"values\": [\"Default-Environment\"]}},(Additional items ...)]}}"
            }
          }
```

### `GetAccessKeyInfo`

- Returns the account identifier for the specified access key ID.<br>Access keys consist of two parts: an access key ID (for example, `AKIAIOSFODNN7EXAMPLE`) and a secret access key (for example, `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`). For more information about access keys, see [Managing Access Keys for IAM Users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the IAM User Guide.<br>When you pass an access key ID to this operation, it returns the ID of the Amazon Web Services account to which the keys belong. Access key IDs beginning with `AKIA` are long-term credentials for an IAM user or the Amazon Web Services account root user. Access key IDs beginning with `ASIA` are temporary credentials that are created using STS operations. If the account in the response belongs to you, you can sign in as the root user and review your root user access keys. Then, you can pull a [credentials report](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html) to learn which IAM user owns the keys. To learn who requested the temporary credentials for an `ASIA` access key, view the STS events in your [CloudTrail logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html) in the IAM User Guide.<br>This operation does not indicate the state of the access key. The key might be active, inactive, or deleted. Active keys might not have permissions to perform an operation. Providing a deleted access key might return an error that the key doesn't exist.
- HTTP: `POST /` with `Action=GetAccessKeyInfo`
- CLI: `aws sts get-access-key-info`
- boto3: `get_access_key_info` (client `sts`)
- IAM actions: `sts:GetAccessKeyInfo`

Request (`GetAccessKeyInfoRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | yes | length 16..128; pattern `^[\w]*$` | The identifier of an access key.<br>This parameter allows (through its regex pattern) a string of characters that can consist of any upper- or lowercase letter or digit. |

Response (`GetAccessKeyInfoResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Account` | string |  | The number used to identify the Amazon Web Services account. |

### `GetCallerIdentity`

- Returns details about the IAM user or role whose credentials are used to call the operation.<br>Note:<br>No permissions are required to perform this operation. If an administrator attaches a policy to your identity that explicitly denies access to the `sts:GetCallerIdentity` action, you can still perform this operation. Permissions are not required because the same information is returned when access is denied. To view an example response, see [I Am Not Authorized to Perform: iam:DeleteVirtualMFADevice](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_general.html#troubleshoot_general_access-denied-delete-mfa) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetCallerIdentity`
- CLI: `aws sts get-caller-identity`
- boto3: `get_caller_identity` (client `sts`)
- IAM actions: `sts:GetCallerIdentity`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:DeleteVirtualMFADevice`

Request (`GetCallerIdentityRequest`):

(no members)

Response (`GetCallerIdentityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserId` | string |  | The unique identifier of the calling entity. The exact value depends on the type of entity that is making the call. The values returned are those listed in the aws:userid column in the [Principal table](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html#principaltable) found on the Policy Variables reference page in the IAM User Guide. |
| `Account` | string |  | The Amazon Web Services account ID number of the account that owns or contains the calling entity. |
| `Arn` | string | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Web Services ARN associated with the calling entity. |

Example from the model (`smithy.api#examples` of `GetCallerIdentity`, lines 3548-3556 of the model file, verbatim): To get details about a calling IAM user

```json
          {
            "title": "To get details about a calling IAM user",
            "documentation": "This example shows a request and response made with the credentials for a user named Alice in the AWS account 123456789012.",
            "output": {
              "UserId": "AKIAI44QH8DHBEXAMPLE",
              "Account": "123456789012",
              "Arn": "arn:aws:iam::123456789012:user/Alice"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetCallerIdentity`, lines 3557-3565 of the model file, verbatim): To get details about a calling user federated with AssumeRole

```json
          {
            "title": "To get details about a calling user federated with AssumeRole",
            "documentation": "This example shows a request and response made with temporary credentials created by AssumeRole. The name of the assumed role is my-role-name, and the RoleSessionName is set to my-role-session-name.",
            "output": {
              "UserId": "AKIAI44QH8DHBEXAMPLE:my-role-session-name",
              "Account": "123456789012",
              "Arn": "arn:aws:sts::123456789012:assumed-role/my-role-name/my-role-session-name"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetCallerIdentity`, lines 3566-3574 of the model file, verbatim): To get details about a calling user federated with GetFederationToken

```json
          {
            "title": "To get details about a calling user federated with GetFederationToken",
            "documentation": "This example shows a request and response made with temporary credentials created by using GetFederationToken. The Name parameter is set to my-federated-user-name.",
            "output": {
              "UserId": "123456789012:my-federated-user-name",
              "Account": "123456789012",
              "Arn": "arn:aws:sts::123456789012:federated-user/my-federated-user-name"
            }
          }
```

### `GetCertificate`

- Returns an X.509 SPIFFE Verifiable Identity Document (X509-SVID) for the workload identity of the calling session. Your workload can use the certificate to prove its identity to peers, for example in mutual TLS (mTLS). The X.509 signer of the workload identity provider that issued the workload identity of the session signs the certificate in the Amazon Web Services Region that you send the request to.<br>You can call `GetCertificate` only with temporary credentials for a role session that has a workload identity, and the workload identity provider must use the SPIFFE naming scheme. You can't call it with long-term IAM user credentials or with federated user credentials from GetFederationToken. Amazon Web Services STS denies the request if the calling session doesn't have a workload identity. Amazon Web Services STS also denies the request if the workload identity template or provider of the session no longer exists.<br>Amazon Web Services STS takes the identity in the certificate from the calling session, not from the request. Amazon Web Services STS uses only the public key from the certificate signing request (CSR) that you provide. The certificate chain in the response can include the root certificate authority (CA) certificate, so don't use it as a source of trust anchors. To verify certificates that Amazon Web Services STS issues, get trust anchors only from GetTrustBundles.<br>To call `GetCertificate`, you must have permission for the `sts:GetCertificate` action. Because Amazon Web Services STS issues the certificate on your behalf, you must also have permission for the `acm-pca:IssueCertificate` and `acm-pca:GetCertificate` actions on the certificate authority (CA) that the signer of the workload identity provider uses.<br>Amazon Web Services STS returns some errors from Amazon Web Services Private CA to you. If Amazon Web Services Private CA denies the request, the request fails with an access denied error. Check your permissions on the CA. If the account that owns the CA has exceeded its Amazon Web Services Private CA quota for issuing certificates, the request fails with a throttling error. Check the quotas for Amazon Web Services Private CA in that account.<br>Note:<br>The `GetCertificate` API is not available on the STS global endpoint. Send requests to an STS endpoint in an Amazon Web Services Region.
- HTTP: `POST /` with `Action=GetCertificate`
- CLI: `aws sts get-certificate`
- boto3: `get_certificate` (client `sts`)
- IAM actions: `sts:GetCertificate`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `acm-pca:IssueCertificate`, `acm-pca:GetCertificate`

Request (`GetCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateSigningRequest` | string | yes | length 1..32768; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A PEM-encoded PKCS #10 certificate signing request (CSR) that contains the public key for the certificate. The CSR must be signed with the matching private key.<br>Amazon Web Services STS uses only the public key from the CSR. Amazon Web Services STS ignores the subject, subject alternative names (SANs), and requested extensions in the CSR. The signing algorithm of the certificate is set by the signer of the workload identity provider, not by the CSR.<br>The CSR can be up to 32,768 characters long. If the CSR is blank, can't be parsed, has a signature that doesn't verify, or uses a key type or key size that the signer doesn't support, the request fails with `MalformedCertificateSigningRequestException`. |
| `MaxDurationSeconds` | integer | no | range 3600..43200 | The time, in seconds, that the certificate is valid. The value can range from 3,600 seconds (1 hour) to 43,200 seconds (12 hours). If you don't specify a value, the certificate is valid for 43,200 seconds (12 hours).<br>The expiration of the calling session doesn't limit this value. The certificate can remain valid after the session that requested it expires. This differs from `GetWebIdentityToken`, which rejects a token duration that ends after the calling session expires. |

Response (`GetCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | string |  | The issued X.509 certificate (X509-SVID), PEM-encoded. The certificate has an empty subject distinguished name (DN) and one URI subject alternative name (SAN) that contains the SPIFFE ID of the workload. You can use the certificate for both client and server authentication. |
| `CertificateChain` | string |  | The PEM-encoded certificate chain that links the certificate to the root certificate authority (CA), in the same format that Amazon Web Services Private CA returns. The chain can include the root CA certificate. Don't use the chain as a source of trust anchors. To get the trust anchors for the provider, call GetTrustBundles. |
| `NotBefore` | timestamp |  | The date and time, in UTC, when the certificate becomes valid. To allow for differences between clocks, Amazon Web Services STS sets this to five minutes before it issues the certificate. |
| `NotAfter` | timestamp |  | The date and time, in UTC, when the certificate expires. This is `MaxDurationSeconds` after Amazon Web Services STS issued the certificate, or 12 hours if you didn't specify `MaxDurationSeconds`. |
| `Subject` | string |  | The SPIFFE ID of the workload, for example `spiffe://example.org/payments/checkout`. This is the same value as the URI subject alternative name (SAN) of the certificate, and comes from the calling session. |

Errors: [`MalformedCertificateSigningRequestException`](shapes-1.md#malformedcertificatesigningrequestexception), [`RegionalSignerUnavailableException`](shapes-1.md#regionalsignerunavailableexception), [`SignerNotConfiguredException`](shapes-1.md#signernotconfiguredexception)

Example from the model (`smithy.api#examples` of `GetCertificate`, lines 3634-3648 of the model file, verbatim): To get an X.509 certificate for the workload identity of the calling session

```json
          {
            "title": "To get an X.509 certificate for the workload identity of the calling session",
            "documentation": "",
            "input": {
              "CertificateSigningRequest": "-----BEGIN CERTIFICATE REQUEST-----\nMIIBETCBuAIBADAAMFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEXAMPLE...\n-----END CERTIFICATE REQUEST-----",
              "MaxDurationSeconds": 3600
            },
            "output": {
              "Certificate": "-----BEGIN CERTIFICATE-----\nMIICxzCCAk2gAwIBAgIQEXAMPLE...\n-----END CERTIFICATE-----",
              "CertificateChain": "-----BEGIN CERTIFICATE-----\nMIICIjCCAaigAwIBAgIQEXAMPLE...\n-----END CERTIFICATE-----",
              "NotBefore": "2026-11-12T16:55:00Z",
              "NotAfter": "2026-11-12T18:00:00Z",
              "Subject": "spiffe://example.org/payments/checkout"
            }
          }
```

### `GetDelegatedAccessToken`

- Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with the assumed principal. This operation allows you to obtain credentials for a specific principal based on a trade-in token, enabling delegation of access to Amazon Web Services resources.
- HTTP: `POST /` with `Action=GetDelegatedAccessToken`
- CLI: `aws sts get-delegated-access-token`
- boto3: `get_delegated_access_token` (client `sts`)
- IAM actions: `sts:GetDelegatedAccessToken`

Request (`GetDelegatedAccessTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TradeInToken` | string | yes | sensitive | The token to exchange for temporary Amazon Web Services credentials. This token must be valid and unexpired at the time of the request. |

Response (`GetDelegatedAccessTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  |  |
| `PackedPolicySize` | integer | range 0..; deprecated: Deprecated. This field is not populated for GetDelegatedAccessToken. | This field is deprecated. It is not populated for `GetDelegatedAccessToken`. |
| `AssumedPrincipal` | string | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the principal that was assumed when obtaining the delegated access token. This ARN identifies the IAM entity whose permissions are granted by the temporary credentials. |

Errors: [`ExpiredTradeInTokenException`](shapes-1.md#expiredtradeintokenexception), [`PackedPolicyTooLargeException`](shapes-1.md#packedpolicytoolargeexception), [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

### `GetFederationToken`

- Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a security token) for a user. A typical use is in a proxy application that gets temporary security credentials on behalf of distributed applications inside a corporate network.<br>You must call the `GetFederationToken` operation using the long-term security credentials of an IAM user. As a result, this call is appropriate in contexts where those credentials can be safeguarded, usually in a server-based application. For a comparison of `GetFederationToken` with the other API operations that produce temporary credentials, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) and [Compare STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html) in the IAM User Guide.<br>Although it is possible to call `GetFederationToken` using the security credentials of an Amazon Web Services account root user rather than an IAM user that you create for the purpose of a proxy application, we do not recommend it. For more information, see [Safeguard your root user credentials and don't use them for everyday tasks](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#lock-away-credentials) in the IAM User Guide.<br>Note:<br>You can create a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with Amazon, Facebook, Google, or an OpenID Connect-compatible identity provider. In this case, we recommend that you use [Amazon Cognito](http://aws.amazon.com/cognito/) or `AssumeRoleWithWebIdentity`. For more information, see [Federation Through a Web-based Identity Provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_assumerolewithwebidentity) in the IAM User Guide.<br>Session duration<br>The temporary credentials are valid for the specified duration, from 900 seconds (15 minutes) up to a maximum of 129,600 seconds (36 hours). The default session duration is 43,200 seconds (12 hours). Temporary credentials obtained by using the root user credentials have a maximum duration of 3,600 seconds (1 hour).<br>Permissions<br>You can use the temporary credentials created by `GetFederationToken` in any Amazon Web Services service with the following exceptions:<br>- You cannot call any IAM operations using the CLI or the Amazon Web Services API. This limitation does not apply to console sessions.<br>- You cannot call any STS operations except `GetCallerIdentity`, `GetScopedCredentials`, or `GetDelegatedAccessToken`.<br>You can use temporary credentials for single sign-on (SSO) to the console.<br>You must pass an inline or managed [session policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters.<br>Though the session policy parameters are optional, if you do not pass a policy, then the resulting federated user session has no permissions. When you pass session policies, the session permissions are the intersection of the IAM user policies and the session policies that you pass. This gives you a way to further restrict the permissions for a federated user. You cannot use session policies to grant more permissions than those that are defined in the permissions policy of the IAM user. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide. For information about using `GetFederationToken` to create temporary security credentials, see [GetFederationToken—Federation Through a Custom Identity Broker](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_getfederationtoken).<br>You can use the credentials to access a resource that has a resource-based policy. If that policy specifically references the federated user session in the `Principal` element of the policy, the session has the permissions allowed by the policy. These permissions are granted in addition to the permissions granted by the session policies.<br>Tags<br>(Optional) You can pass tag key-value pairs to your session. These are called session tags. For more information about session tags, see [Passing Session Tags in STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) in the IAM User Guide.<br>Note:<br>You can create a mobile-based or browser-based app that can authenticate users using a web identity provider like Login with Amazon, Facebook, Google, or an OpenID Connect-compatible identity provider. In this case, we recommend that you use [Amazon Cognito](http://aws.amazon.com/cognito/) or `AssumeRoleWithWebIdentity`. For more information, see [Federation Through a Web-based Identity Provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_assumerolewithwebidentity) in the IAM User Guide.<br>An administrator must grant you the permissions necessary to pass session tags. The administrator can also create granular permissions to allow you to pass only specific session tags. For more information, see [Tutorial: Using Tags for Attribute-Based Access Control](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_attribute-based-access-control.html) in the IAM User Guide.<br>Tag key–value pairs are not case sensitive, but case is preserved. This means that you cannot have separate `Department` and `department` tag keys. Assume that the user that you are federating has the `Department`=`Marketing` tag and you pass the `department`=`engineering` session tag. `Department` and `department` are not saved as separate tags, and the session tag passed in the request takes precedence over the user tag.
- HTTP: `POST /` with `Action=GetFederationToken`
- CLI: `aws sts get-federation-token`
- boto3: `get_federation_token` (client `sts`)
- IAM actions: `sts:GetFederationToken`, `sts:TagSession`

Request (`GetFederationTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 2..32; pattern `^[\w+=,.@-]*$` | The name of the federated user. The name is used as an identifier for the temporary security credentials (such as `Bob`). For example, you can reference the federated user name in a resource-based policy, such as in an Amazon S3 bucket policy.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@- |
| `Policy` | string | no | length 1..2048; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | An IAM policy in JSON format that you want to use as an inline session policy.<br>You must pass an inline or managed [session policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies.<br>This parameter is optional. However, if you do not pass any session policies, then the resulting federated user session has no permissions.<br>When you pass session policies, the session permissions are the intersection of the IAM user policies and the session policies that you pass. This gives you a way to further restrict the permissions for a federated user. You cannot use session policies to grant more permissions than those that are defined in the permissions policy of the IAM user. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>The resulting credentials can be used to access a resource that has a resource-based policy. If that policy specifically references the federated user session in the `Principal` element of the policy, the session has the permissions allowed by the policy. These permissions are granted in addition to the permissions that are granted by the session policies.<br>The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters. |
| `PolicyArns` | list<[PolicyDescriptorType](shapes-1.md#policydescriptortype)> | no |  | The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as a managed session policy. The policies must exist in the same account as the IAM user that is requesting federated access.<br>You must pass an inline or managed [session policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) to this operation. You can pass a single JSON policy document to use as an inline session policy. You can also specify up to 10 managed policy Amazon Resource Names (ARNs) to use as managed session policies. The plaintext that you use for both inline and managed session policies can't exceed 2,048 characters. You can provide up to 10 managed policy ARNs. For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.<br>This parameter is optional. However, if you do not pass any session policies, then the resulting federated user session has no permissions.<br>When you pass session policies, the session permissions are the intersection of the IAM user policies and the session policies that you pass. This gives you a way to further restrict the permissions for a federated user. You cannot use session policies to grant more permissions than those that are defined in the permissions policy of the IAM user. For more information, see [Session Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session) in the IAM User Guide.<br>The resulting credentials can be used to access a resource that has a resource-based policy. If that policy specifically references the federated user session in the `Principal` element of the policy, the session has the permissions allowed by the policy. These permissions are granted in addition to the permissions that are granted by the session policies. |
| `DurationSeconds` | integer | no | range 900..129600 | The duration, in seconds, that the session should last. Acceptable durations for federation sessions range from 900 seconds (15 minutes) to 129,600 seconds (36 hours), with 43,200 seconds (12 hours) as the default. Sessions obtained using root user credentials are restricted to a maximum of 3,600 seconds (one hour). If the specified duration is longer than one hour, the session obtained by using root user credentials defaults to one hour. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of session tags. Each session tag consists of a key name and an associated value. For more information about session tags, see [Passing Session Tags in STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) in the IAM User Guide.<br>This parameter is optional. You can pass up to 50 session tags. The plaintext session tag keys can’t exceed 128 characters and the values can’t exceed 256 characters. For these and additional limits, see [IAM and STS Character Limits](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-limits.html#reference_iam-limits-entity-length) in the IAM User Guide.<br>You can pass a session tag with the same key as a tag that is already attached to the user you are federating. When you do, session tags override a user tag with the same key.<br>Tag key–value pairs are not case sensitive, but case is preserved. This means that you cannot have separate `Department` and `department` tag keys. Assume that the role has the `Department`=`Marketing` tag and you pass the `department`=`engineering` session tag. `Department` and `department` are not saved as separate tags, and the session tag passed in the request takes precedence over the role tag. |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |

Response (`GetFederationTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials, which include an access key ID, a secret access key, and a security (or session) token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `FederatedUser` | [FederatedUser](shapes-1.md#federateduser) |  | Identifiers for the federated user associated with the credentials (such as `arn:aws:sts::123456789012:federated-user/Bob` or `123456789012:Bob`). You can use the federated user's ARN in your resource-based policies, such as an Amazon S3 bucket policy. |
| `PackedPolicySize` | integer | range 0..; deprecated: Deprecated. Replaced by SessionTokenUtilization. | The percentage (0-100) of the maximum allowed session token size that the returned session token consumes.<br>This field is deprecated. Use `SessionTokenUtilization` instead. |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |

Errors: [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PackedPolicyTooLargeException`](shapes-1.md#packedpolicytoolargeexception), [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

Example from the model (`smithy.api#examples` of `GetFederationToken`, lines 3799-3830 of the model file, verbatim): To get temporary credentials for a role by using GetFederationToken

```json
          {
            "title": "To get temporary credentials for a role by using GetFederationToken",
            "documentation": "",
            "input": {
              "Name": "testFedUserSession",
              "Policy": "escaped-JSON-IAM-POLICY",
              "DurationSeconds": 3600,
              "Tags": [
                {
                  "Key": "Project",
                  "Value": "Pegasus"
                },
                {
                  "Key": "Cost-Center",
                  "Value": "98765"
                }
              ]
            },
            "output": {
              "Credentials": {
                "SessionToken": "AQoDYXdzEPT//////////wEXAMPLEtc764bNrC9SAPBSM22wDOk4x4HIZ8j4FZTwdQWLWsKWHGBuFqwAeMicRXmxfpSPfIeoIYRqTflfKD8YUuwthAx7mSEI/qkPpKPi/kMcGdQrmGdeehM4IC1NtBmUpp2wUE8phUZampKsburEDy0KPkyQDYwT7WZ0wq5VSXDvp75YU9HFvlRd8Tx6q6fE8YQcHNVXAkiY9q6d+xo0rKwT38xVqr7ZD0u0iPPkUL64lIZbqBAz+scqKmlzm8FDrypNC9Yjc8fPOLn9FX9KSYvKTr4rvx3iSIlTJabIQwj2ICCR/oLxBA==",
                "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzEXAMPLEKEY",
                "Expiration": "2011-07-15T23:28:33.359Z",
                "AccessKeyId": "AKIAIOSFODNN7EXAMPLE"
              },
              "FederatedUser": {
                "Arn": "arn:aws:sts::123456789012:federated-user/Bob",
                "FederatedUserId": "123456789012:Bob"
              },
              "PackedPolicySize": 8
            }
          }
```

### `GetScopedCredentials`

- Returns a set of temporary security credentials that are scoped down from the caller's existing temporary security credentials. `GetScopedCredentials` preserves the caller's identity while narrowing the permissions and optionally shortening the session lifetime.<br>For a comparison of `GetScopedCredentials` with the other API operations that produce temporary security credentials, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) and [Compare STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html) in the IAM User Guide.<br>Credential requirements<br>You can only call `GetScopedCredentials` with temporary security credentials, for example, credentials from an assumed role or a federated session. You cannot call it with IAM user credentials or root credentials. If you want to scope down IAM user credentials, first call `GetSessionToken` to get temporary security credentials, and then call `GetScopedCredentials` with those credentials.<br>Note:<br>The `GetScopedCredentials` API is not available on the STS Global endpoint.
- HTTP: `POST /` with `Action=GetScopedCredentials`
- CLI: `aws sts get-scoped-credentials`
- boto3: `get_scoped_credentials` (client `sts`)
- IAM actions: `sts:GetScopedCredentials`

Request (`GetScopedCredentialsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | no | length 1..2048; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | An IAM policy in JSON format that you want to use as a scope down policy.<br>A request must provide at least one of `Policy` or `DurationSeconds`. Both parameters are optional individually, but you must specify at least one of them.<br>The resulting session's permissions are the intersection of the calling session's existing permissions and this scope down policy. You cannot use this scope down policy to grant more permissions than the calling session already has.<br>The plaintext of the scope down policy cannot exceed 2,048 characters. The JSON policy characters can be any ASCII character from the space character to the end of the valid character list (\u0020 through \u00FF). It can also include the tab (\u0009), linefeed (\u000A), and carriage return (\u000D) characters.<br>Note:<br>If the session token exceeds the maximum allowed size, `GetScopedCredentials` returns a `PackedPolicyTooLarge` error. Reduce the size of the scope down policy and try again.<br>If the document is not valid IAM policy JSON, `GetScopedCredentials` returns a `MalformedPolicyDocument` error. Correct the policy document and try again. |
| `DurationSeconds` | integer | no | range 1..129600 | The duration, in seconds, of the resulting scoped down credentials. The value can range from 1 second to 129,600 seconds (36 hours).<br>If you do not specify this value, the scoped down credentials will inherit the calling session's expiration time. |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |
| `ScopedSessionDescription` | string | no | length 2..256; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A caller-supplied description of the scoped session. The value cannot exceed 256 characters. This description is logged to CloudTrail for the request, so you can use it to record the purpose of the scoped session. |

Response (`GetScopedCredentialsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials for the scoped down session, which include an access key ID, a secret access key, and a security token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `SessionInfo` | [ScopedSession](shapes-1.md#scopedsession) |  | Metadata about the resulting scoped session, including its identifier and ARN. Because the identity does not change, the identifiers reflect the same principal and session name as the calling session. |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |
| `ScopedPoliciesCount` | integer | range 0.. | `GetScopedCredentials` can be called recursively and `ScopedPoliciesCount` specifies the number of scope down policies applied to the session. Each recursive call adds another scope down policy layer. A maximum of 3 scope down policy layers are allowed per session. If a session already has 3 `GetScopedCredentials` scope-down policies, a subsequent `GetScopedCredentials` call that supplies a `Policy` (attempting to append a fourth scope-down policy) is denied. |
| `SourceIdentity` | string | length 2..256; pattern `^[\w+=,.@-]*$` | The source identity of the calling session, carried forward unchanged. This operation never sets or modifies the source identity; it reflects the value established when the source identity was first set. For more information, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html) in the IAM User Guide. |

Errors: [`InsufficientSessionLifetimeException`](shapes-1.md#insufficientsessionlifetimeexception), [`InvalidSubjectCredentialsException`](shapes-1.md#invalidsubjectcredentialsexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PackedPolicyTooLargeException`](shapes-1.md#packedpolicytoolargeexception)

Example from the model (`smithy.api#examples` of `GetScopedCredentials`, lines 3938-3959 of the model file, verbatim): To scope down existing temporary credentials

```json
          {
            "title": "To scope down existing temporary credentials",
            "documentation": "",
            "input": {
              "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Action\":\"s3:GetObject\",\"Resource\":\"arn:aws:s3:::example-bucket/*\"}]}",
              "DurationSeconds": 3600
            },
            "output": {
              "Credentials": {
                "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
                "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzEXAMPLEKEY",
                "SessionToken": "AQoEXAMPLEH4aoAH0gNCAPyJxz4BlCFFxWNE1OPTgk5TthT+FvwqnKwRcOIfrRh3c/LTo6UDdyJwOOvEVPvLXCrrrUtdnniCEXAMPLE/IvU1dYUg2RVAJBanLiHb4IgRmpRV3zrkuWJOgQs8IZZaIv2BXIa2R4OlgkBN9bkUDNCJiBeb/AXlzBBko7b15fjrBs2+cTQtpZ3CYWFXG8C5zqx37wnOE49mRl/+OtkIKGO7fAE",
                "Expiration": "2011-07-15T23:28:33.359Z"
              },
              "SessionInfo": {
                "ScopedSessionId": "AROAEXAMPLEID:example-session",
                "Arn": "arn:aws:sts::123456789012:assumed-role/example-role/example-session"
              },
              "ScopedPoliciesCount": 1,
              "SourceIdentity": "example-source-identity"
            }
          }
```

### `GetSessionToken`

- Returns a set of temporary credentials for an Amazon Web Services account or IAM user. The credentials consist of an access key ID, a secret access key, and a security token. Typically, you use `GetSessionToken` if you want to use MFA to protect programmatic calls to specific Amazon Web Services API operations like Amazon EC2 `StopInstances`.<br>MFA-enabled IAM users must call `GetSessionToken` and submit an MFA code that is associated with their MFA device. Using the temporary security credentials that the call returns, IAM users can then make programmatic calls to API operations that require MFA authentication. An incorrect MFA code causes the API to return an access denied error. For a comparison of `GetSessionToken` with the other API operations that produce temporary credentials, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) and [Compare STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html) in the IAM User Guide.<br>Note:<br>No permissions are required for users to perform this operation. The purpose of the `sts:GetSessionToken` operation is to authenticate the user using MFA. You cannot use policies to control authentication operations. For more information, see [Permissions for GetSessionToken](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getsessiontoken.html) in the IAM User Guide.<br>Session Duration<br>The `GetSessionToken` operation must be called by using the long-term Amazon Web Services security credentials of an IAM user. Credentials that are created by IAM users are valid for the duration that you specify. This duration can range from 900 seconds (15 minutes) up to a maximum of 129,600 seconds (36 hours), with a default of 43,200 seconds (12 hours). Credentials based on account credentials can range from 900 seconds (15 minutes) up to 3,600 seconds (1 hour), with a default of 1 hour.<br>Permissions<br>The temporary security credentials created by `GetSessionToken` can be used to make API calls to any Amazon Web Services service with the following exceptions:<br>- You cannot call any IAM API operations unless MFA authentication information is included in the request.<br>- You cannot call any STS API except `AssumeRole`, `GetCallerIdentity`, `GetScopedCredentials`, `GetWebIdentityToken`, or `GetDelegatedAccessToken`.<br>The credentials that `GetSessionToken` returns are based on permissions associated with the IAM user whose credentials were used to call the operation. The temporary credentials have the same permissions as the IAM user.<br>Note:<br>Although it is possible to call `GetSessionToken` using the security credentials of an Amazon Web Services account root user rather than an IAM user, we do not recommend it. If `GetSessionToken` is called using root user credentials, the temporary credentials have root user permissions. For more information, see [Safeguard your root user credentials and don't use them for everyday tasks](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#lock-away-credentials) in the IAM User Guide<br>For more information about using `GetSessionToken` to create temporary credentials, see [Temporary Credentials for Users in Untrusted Environments](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_getsessiontoken) in the IAM User Guide.
- HTTP: `POST /` with `Action=GetSessionToken`
- CLI: `aws sts get-session-token`
- boto3: `get_session_token` (client `sts`)
- IAM actions: `sts:GetSessionToken`

Request (`GetSessionTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationSeconds` | integer | no | range 900..129600 | The duration, in seconds, that the credentials should remain valid. Acceptable durations for IAM user sessions range from 900 seconds (15 minutes) to 129,600 seconds (36 hours), with 43,200 seconds (12 hours) as the default. Sessions for Amazon Web Services account owners are restricted to a maximum of 3,600 seconds (one hour). If the duration is longer than one hour, the session for Amazon Web Services account owners defaults to one hour. |
| `SerialNumber` | string | no | length 9..256; pattern `^[\w+=/:,.@-]*$` | The identification number of the MFA device that is associated with the IAM user who is making the `GetSessionToken` call. Specify this value if the IAM user has a policy that requires MFA authentication. The value is either the serial number for a hardware device (such as `GAHT12345678`) or an Amazon Resource Name (ARN) for a virtual device (such as `arn:aws:iam::123456789012:mfa/user`). You can find the device for an IAM user by going to the Amazon Web Services Management Console and viewing the user's security credentials.<br>The regex used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric characters with no spaces. You can also include underscores or any of the following characters: =,.@:/- |
| `TokenCode` | string | no | length 6..6; pattern `^[\d]*$` | The value provided by the MFA device, if MFA is required. If any policy requires the IAM user to submit an MFA code, specify this value. If MFA authentication is required, the user must provide a code when requesting a set of temporary security credentials. A user who fails to provide the code receives an "access denied" response when requesting resources that require MFA authentication.<br>The format for this parameter, as described by its regex pattern, is a sequence of six numeric digits. |
| `MinimumSessionTokenSize` | integer | no | range 0..4096 |  |

Response (`GetSessionTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) |  | The temporary security credentials, which include an access key ID, a secret access key, and a security (or session) token.<br>Note:<br>The size of the security token that STS API operations return is not fixed. We strongly recommend that you make no assumptions about the maximum size. |
| `SessionTokenUtilization` | integer | range 0.. |  |
| `SessionTokenSize` | integer | range 0.. |  |

Errors: [`RegionDisabledException`](shapes-1.md#regiondisabledexception)

Example from the model (`smithy.api#examples` of `GetSessionToken`, lines 4047-4063 of the model file, verbatim): To get temporary credentials for an IAM user or an AWS account

```json
          {
            "title": "To get temporary credentials for an IAM user or an AWS account",
            "documentation": "",
            "input": {
              "DurationSeconds": 3600,
              "SerialNumber": "YourMFASerialNumber",
              "TokenCode": "123456"
            },
            "output": {
              "Credentials": {
                "SessionToken": "AQoEXAMPLEH4aoAH0gNCAPyJxz4BlCFFxWNE1OPTgk5TthT+FvwqnKwRcOIfrRh3c/LTo6UDdyJwOOvEVPvLXCrrrUtdnniCEXAMPLE/IvU1dYUg2RVAJBanLiHb4IgRmpRV3zrkuWJOgQs8IZZaIv2BXIa2R4OlgkBN9bkUDNCJiBeb/AXlzBBko7b15fjrBs2+cTQtpZ3CYWFXG8C5zqx37wnOE49mRl/+OtkIKGO7fAE",
                "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzEXAMPLEKEY",
                "Expiration": "2011-07-11T19:55:29.611Z",
                "AccessKeyId": "AKIAIOSFODNN7EXAMPLE"
              }
            }
          }
```

### `GetTrustBundles`

- Returns the trust bundles for a workload identity provider. Relying parties use a trust bundle to verify the X509-SVIDs and JWT-SVIDs of the workloads of that provider. For more information, see GetCertificate and GetWebIdentityToken.<br>A trust bundle contains the public keys that the provider currently publishes. Amazon Web Services STS publishes the key of a new signer before the signer starts signing. After a signer stops signing, Amazon Web Services STS continues to publish its key for at least as long as any certificate or token that it signed is valid. Get the trust bundle again at the interval in its `spiffe_refresh_hint` value, and trust every key that it contains. If the provider has no signers, the trust bundle contains no keys.<br>You can get the trust bundles for a provider that your account owns. For a provider that an organization owns, you can get its trust bundles from any account in that organization. If you specify a provider that doesn't exist or that is outside that scope, the request fails with `ResourceNotFoundException`.<br>You can call `GetTrustBundles` with long-term or temporary credentials. You must have permission for the `sts:GetTrustBundles` action. The action doesn't support resource-level permissions.<br>Note:<br>The `GetTrustBundles` API is not available on the STS global endpoint. Send requests to an STS endpoint in an Amazon Web Services Region.
- HTTP: `POST /` with `Action=GetTrustBundles`
- CLI: `aws sts get-trust-bundles`
- boto3: `get_trust_bundles` (client `sts`)
- IAM actions: `sts:GetTrustBundles`

Request (`GetTrustBundlesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderArn` | string | yes | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the workload identity provider. The ARN of a provider that an account owns contains the account ID, and the ARN of a provider that an organization owns contains the organization ID in place of the account ID. For example:<br>- `arn:aws:iam::444455556666:workload-identity-provider/provider-id`<br>- `arn:aws:iam::o-a1b2c3d4e5:workload-identity-provider/provider-id`<br>If the value isn't a valid workload identity provider ARN, the request fails with a validation error. |

Response (`GetTrustBundlesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustBundles` | list<[TrustBundleEntry](shapes-1.md#trustbundleentry)> |  | The trust bundles for the provider, one for each trust domain. Currently, this list contains one trust bundle, for the trust domain of the provider. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetTrustBundles`, lines 4133-4147 of the model file, verbatim): To get the trust bundles for a workload identity provider

```json
          {
            "title": "To get the trust bundles for a workload identity provider",
            "documentation": "",
            "input": {
              "ProviderArn": "arn:aws:iam::444455556666:workload-identity-provider/provider-id"
            },
            "output": {
              "TrustBundles": [
                {
                  "TrustDomain": "example.org",
                  "Bundle": "{\"spiffe_refresh_hint\":300,\"keys\":[{\"use\":\"x509-svid\",\"kty\":\"EC\",\"crv\":\"P-256\",\"x\":\"EXAMPLE...\",\"y\":\"EXAMPLE...\",\"x5c\":[\"MIICIjCCAaigAwIBAgIQEXAMPLE...\"]},{\"use\":\"jwt-svid\",\"kty\":\"EC\",\"crv\":\"P-384\",\"x\":\"EXAMPLE...\",\"y\":\"EXAMPLE...\",\"kid\":\"EXAMPLEKEYID\"}]}"
                }
              ]
            }
          }
```

### `GetWebIdentityToken`

- Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity or, if you set `SubjectMode` to `OriginIdentity`, the human user or workload on whose behalf the calling session acts. The returned JWT can be used to authenticate with external services that support OIDC discovery. The token is signed by Amazon Web Services STS and can be publicly verified using the verification keys published at the issuer's JWKS endpoint.<br>For a token of type `AWSIdentity` (the default), the `sub` (subject) claim contains the identity that `SubjectMode` selects. Whichever subject mode you use, the `principal_id` claim under the `https://sts.amazonaws.com/` namespace contains the ARN of the principal that requested the token, when that principal has an ARN. For a role session, this is the ARN of the role.<br>If you set `TokenType` to `JWT_SVID`, Amazon Web Services STS instead returns a JWT SPIFFE Verifiable Identity Document (JWT-SVID) for the workload identity of the calling session. You can request a JWT-SVID only with temporary credentials for a role session that has a workload identity, and the workload identity provider must use the SPIFFE naming scheme. Amazon Web Services STS sets the `sub` claim to the SPIFFE ID of the workload and the `iss` claim from the workload identity provider, and signs the token with the JWT signer of the provider.<br>A JWT-SVID contains only the `sub`, `aud`, `iss`, `iat`, `exp`, and `jti` claims. You must specify exactly one audience for a JWT-SVID, and you can't specify `Tags`.<br>The `iss` claim of a JWT-SVID identifies a public issuer endpoint that publishes OpenID Connect (OIDC) discovery metadata and a JSON Web Key Set (JWKS) for the provider. Services that verify the token (relying parties) can verify a JWT-SVID through standard OIDC discovery from the `iss` value, in the same way as a token of type `AWSIdentity`. They can also verify it with the trust bundle that GetTrustBundles returns.<br>`TokenType` is mutually exclusive with `SubjectMode` and `Scope`. If you specify `TokenType`, with either value, you can't also specify `SubjectMode` or `Scope`.<br>Note:<br>The `GetWebIdentityToken` API is not available on the STS Global endpoint.
- HTTP: `POST /` with `Action=GetWebIdentityToken`
- CLI: `aws sts get-web-identity-token`
- boto3: `get_web_identity_token` (client `sts`)
- IAM actions: `sts:GetWebIdentityToken`, `sts:SetWebIdentityTokenScope`, `sts:TagGetWebIdentityToken`

Request (`GetWebIdentityTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audience` | list<string> | yes | length 1..10 | The intended recipient of the web identity token. This value populates the `aud` claim in the JWT and should identify the service or application that will validate and use the token. The external service should verify this claim to ensure the token was intended for their use.<br>If you set `TokenType` to `JWT_SVID`, you must specify exactly one audience. |
| `DurationSeconds` | integer | no | range 60..3600 | The duration, in seconds, for which the JSON Web Token (JWT) will remain valid. The value can range from 60 seconds (1 minute) to 3600 seconds (1 hour). If not specified, the default duration is 300 seconds (5 minutes). The token is designed to be short-lived and should be used for proof of identity, then exchanged for credentials or short-lived tokens in the external service.<br>The token can't remain valid after the calling session expires. If the requested duration ends after the calling session expires, Amazon Web Services STS rejects the request with `SessionDurationEscalationException`. This applies to both token types. A certificate from GetCertificate, in contrast, can remain valid after the session that requested it expires. |
| `SigningAlgorithm` | string | yes | length 5..5 | The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values are RS256 (RSA with SHA-256) and ES384 (ECDSA using P-384 curve with SHA-384). You can use either algorithm with both token types, `AWSIdentity` and `JWT_SVID`. |
| `Scope` | string | no | length 1..256; pattern `^[\x21\x23-\x2B\x2D-\x5B\x5D-\x7E]+( [\x21\x23-\x2B\x2D-\x5B\x5D-\x7E]+)*$` | One or more OAuth 2.0 scope values to include in the JSON Web Token (JWT). Amazon Web Services STS copies the value exactly as you send it into the top-level `scope` claim of the token. If you don't specify `Scope`, the token doesn't include a `scope` claim.<br>Separate multiple values with a single space, as defined in [RFC 6749, section 3.3](https://www.rfc-editor.org/rfc/rfc6749#section-3.3) on the IETF website. Don't begin or end `Scope` with a space. Each scope value can contain printable ASCII characters except spaces, double quotation marks (`"`), commas (`,`), and backslashes (`\`).<br>You can't repeat a scope value. Scope values are case sensitive. This means that `read` and `READ` are separate values.<br>`Scope` and `TokenType` are mutually exclusive. If you specify both, Amazon Web Services STS rejects the request with a validation error, whichever value of `TokenType` you specify.<br>You can specify `Scope` only when `SubjectMode` is `OriginIdentity` and you request exactly one audience. To specify `Scope`, the calling principal must have permission for the `sts:SetWebIdentityTokenScope` action in addition to `sts:GetWebIdentityToken`. You can use the multivalued `sts:IdentityTokenScope` condition key in a policy to control which scope values a principal can request. |
| `SubjectMode` | [webIdentityTokenSubjectModeType](shapes-1.md#webidentitytokensubjectmodetype) | no |  | Specifies which identity STS puts in the `sub` (subject) claim of the JSON Web Token (JWT). Valid values are `AWSIdentity` and `OriginIdentity`. If you don't specify a value, Amazon Web Services STS uses `AWSIdentity`.<br>`SubjectMode` and `TokenType` are mutually exclusive. If you specify both, Amazon Web Services STS rejects the request with a validation error, whichever value of `TokenType` you specify.<br>- `AWSIdentity` – The `sub` claim contains the ARN of the calling Amazon Web Services principal.<br>- `OriginIdentity` – The `sub` claim contains the value of the `aws:OriginIdentity/Subject` key in the trusted identity propagation context of the calling session. For example, this can identify the human user or workload on whose behalf the calling session acts. Amazon Web Services STS also adds a `subject_mode` claim to the token.<br>To use `OriginIdentity`, the trusted identity propagation context of the calling session must contain the `aws:OriginIdentity/Subject` key and either the `aws:OriginIdentity/Issuer` key or the `aws:OriginIdentity/FederatedProviderArn` key. If it doesn't, or if the subject is blank, Amazon Web Services STS rejects the request with a validation error.<br>Amazon Web Services STS denies the request if the subject begins with the text `arn:`, in any combination of uppercase and lowercase letters. Amazon Web Services STS also denies the request if the subject begins or ends with a space, or contains a control, format, or separator character other than a space.<br>You can use the `sts:SubjectMode` condition key in a policy to control which subject modes a principal can request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of tags to include in the JSON Web Token (JWT). These tags are added as custom claims to the JWT and can be used by the downstream service for authorization decisions.<br>You can't specify `Tags` if you set `TokenType` to `JWT_SVID`. |
| `TokenType` | [webIdentityTokenTypeType](shapes-1.md#webidentitytokentypetype) | no |  | The type of token to return. Valid values are `AWSIdentity` and `JWT_SVID`. If you don't specify a value, Amazon Web Services STS uses `AWSIdentity`. Each value returns the following type of token:<br>AWSIdentity<br>A JSON Web Token (JWT) that represents the calling Amazon Web Services identity. You can verify it with the keys at the issuer's JSON Web Key Set (JWKS) endpoint.<br>JWT_SVID<br>A JWT SPIFFE Verifiable Identity Document (JWT-SVID) for the workload identity of the calling session. You can request a JWT-SVID only with temporary credentials for a role session that has a workload identity, and the workload identity provider must use the SPIFFE naming scheme. Amazon Web Services STS sets the `sub` claim to the SPIFFE ID of the workload and the `iss` claim from the workload identity provider. You can't set either value in the request. You can verify a JWT-SVID through OIDC discovery from its `iss` claim, or with the trust bundle that `GetTrustBundles` returns.<br>With `JWT_SVID`, you must specify exactly one audience, and you can't specify `Tags`.<br>`TokenType` is mutually exclusive with `SubjectMode` and `Scope`. If you specify `TokenType`, with either value, and also specify `SubjectMode` or `Scope`, Amazon Web Services STS rejects the request with a validation error.<br>You can use the `sts:TokenType` condition key in a policy to control which token types a principal can request. |

Response (`GetWebIdentityTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebIdentityToken` | string | sensitive | A signed JSON Web Token (JWT) that represents the caller's Amazon Web Services identity or, if you set `SubjectMode` to `OriginIdentity`, the human user or workload on whose behalf the calling session acts. The token contains standard JWT claims such as subject, audience, expiration time, and additional identity attributes added by STS as custom claims. These can include the `principal_id` claim, which contains the ARN of the principal that requested the token, whichever subject mode you use. You can also add your own custom claims to the token by passing tags as request parameters to the `GetWebIdentityToken` API. The token is signed using the specified signing algorithm and can be verified using the verification keys available at the issuer's JWKS endpoint.<br>If you set `TokenType` to `JWT_SVID`, the token is a SPIFFE JWT-SVID instead. A JWT-SVID contains only the `sub` (the SPIFFE ID of the workload), `aud`, `iss`, `iat`, `exp`, and `jti` claims. You can verify it through OIDC discovery from its `iss` claim, or with the trust bundle that `GetTrustBundles` returns. |
| `Expiration` | timestamp |  | The date and time when the web identity token expires, in UTC. The expiration is determined by adding the `DurationSeconds` value to the time the token was issued. After this time, the token should no longer be considered valid. |

Errors: [`JWTPayloadSizeExceededException`](shapes-1.md#jwtpayloadsizeexceededexception), [`OutboundWebIdentityFederationDisabledException`](shapes-1.md#outboundwebidentityfederationdisabledexception), [`RegionalSignerUnavailableException`](shapes-1.md#regionalsignerunavailableexception), [`SessionDurationEscalationException`](shapes-1.md#sessiondurationescalationexception), [`SignerNotConfiguredException`](shapes-1.md#signernotconfiguredexception)

### `IssueWorkloadIdentityContext`

- Issues a workload identity context for a workload that an Amazon Web Services service runs for you. The service passes the context to AssumeRole in `ProvidedContexts` to get temporary security credentials for the workload. The resulting role session has the workload identity. If the workload identity provider uses the SPIFFE naming scheme, your workload can then call GetCertificate, or GetWebIdentityToken with a `TokenType` of `JWT_SVID`.<br>Amazon Web Services services that run workloads call this operation with their own service credentials. You don't call it yourself. The service describes the workload in an attestation document, and names a workload identity template in `WorkloadIdentityTemplateArn`. Amazon Web Services STS builds the identity of the workload from the template and the attested values.<br>The service must also name the account and the resource that it acts for, which Amazon Web Services STS makes available as the `aws:SourceAccount` and `aws:SourceArn` condition keys. For a template that an account owns, the source account must be that account. For one that an organization owns, the source account must be a member of that organization.<br>Amazon Web Services STS issues the context only if the template has an attestation policy, and that policy allows the calling service to issue it for the attested values. The attestation policy sees each attested value as a condition key whose name begins with `aws:WorkloadAttestation/aws/`. If the policy doesn't allow the request, or the template doesn't exist, the request fails with `AccessDenied`.<br>A context can be redeemed only by the service that requested it, with the same source account and source ARN, only for the role in `TargetRoleArn`, and only until `Expiration`. The role session that `AssumeRole` returns ends no later than `SessionExpiration`. The trust policy of the role must allow the `sts:AssumeRole` action for the calling service.<br>Note:<br>The `IssueWorkloadIdentityContext` API is not available on the STS global endpoint or in every partition. Send requests to an STS endpoint in an Amazon Web Services Region where the API is available.
- HTTP: `POST /` with `Action=IssueWorkloadIdentityContext`
- CLI: `aws sts issue-workload-identity-context`
- boto3: `issue_workload_identity_context` (client `sts`)
- IAM actions: `sts:IssueWorkloadIdentityContext`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sts:AssumeRole`

Request (`IssueWorkloadIdentityContextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadIdentityTemplateArn` | string | no | length 20..2048; pattern `^arn:[^:]+:iam::(\d{12}\|o-[a-z0-9]{10,32}):workload-identity-template/[\w+=,.@/-]+$` | The Amazon Resource Name (ARN) of the workload identity template that Amazon Web Services STS uses to build the identity of the workload from the attested values. The ARN of a template that an organization owns contains the organization ID in place of the account ID.<br>If you don't specify a template, the request fails with a validation error. |
| `AttestationDocument` | string | yes | length 1..2048 | The facts that the calling service attests about the workload, as a JSON object. The keys and value types that the document can contain are set for each calling service. The document must be a single JSON object of up to 2,048 characters, with at least one key. Each value is a non-empty string of printable characters.<br>Amazon Web Services STS records the attestation document in the CloudTrail event for the request, so don't put secrets in it. If the document isn't valid, the request fails with `InvalidAttestationDocumentException`. |
| `TargetRoleArn` | string | no | length 20..2048; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u0085\u00A0-\uD7FF\uE000-\uFFFD\u10000-\u10FFFF]+$` | The Amazon Resource Name (ARN) of the role that the calling service assumes with the context. The role must be in the account that owns the template. For a template that an organization owns, the role must be in the source account. If the role doesn't exist or is in another account, the request fails with `AccessDenied`.<br>If you don't specify a role, the response contains only the `Subject` and the `ProviderArn`, with no context assertion to pass to `AssumeRole`. |
| `DurationSeconds` | integer | no | range 60..300 | The time, in seconds, during which the calling service can pass the context to `AssumeRole`. The value can range from 60 seconds (1 minute) to 300 seconds (5 minutes). If you don't specify a value, the value is 60 seconds. |
| `SessionDurationSeconds` | integer | no | range 900..43200 | The longest time, in seconds, that a role session from this context can last, counted from when Amazon Web Services STS issues the context. The value can range from 900 seconds (15 minutes) to 43,200 seconds (12 hours). The role session that `AssumeRole` returns ends at the earlier of this time and the session duration that the `AssumeRole` request sets.<br>If you don't specify a value, the context doesn't limit the session duration. |

Response (`IssueWorkloadIdentityContextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProvidedContext` | [ProvidedContext](shapes-1.md#providedcontext) |  | The context to pass to AssumeRole in `ProvidedContexts`. `ProviderArn` is the ARN of the workload identity provider that issued the context. `ContextAssertion` is the signed and encrypted context. It is present only if the request specified `TargetRoleArn`.<br>Pass the context as the only entry in `ProvidedContexts`. Treat the context assertion like a credential until it expires. |
| `Subject` | string |  | The identifier of the workload, up to 256 characters. For a workload identity provider that uses the SPIFFE naming scheme, this is the SPIFFE ID of the workload, for example `spiffe://example.org/payments/checkout`. A role session from this context carries this value as the identity of the workload. |
| `Audience` | string | length 1..255 | The Amazon Web Services service principal that can pass the context to `AssumeRole`. This is the service principal of the caller. Present only if the request specified `TargetRoleArn`. |
| `Expiration` | timestamp |  | The date and time, in UTC, after which `AssumeRole` no longer accepts the context. Present only if the request specified `TargetRoleArn`. |
| `SessionExpiration` | timestamp |  | The latest date and time, in UTC, at which a role session from this context can end. Present only if the request specified both `TargetRoleArn` and `SessionDurationSeconds`. |

Errors: [`InvalidAttestationDocumentException`](shapes-1.md#invalidattestationdocumentexception), [`InvalidWorkloadIdentityConfigurationException`](shapes-1.md#invalidworkloadidentityconfigurationexception)

Example from the model (`smithy.api#examples` of `IssueWorkloadIdentityContext`, lines 4482-4502 of the model file, verbatim): To issue a workload identity context for a workload

```json
          {
            "title": "To issue a workload identity context for a workload",
            "documentation": "",
            "input": {
              "WorkloadIdentityTemplateArn": "arn:aws:iam::444455556666:workload-identity-template/checkout",
              "AttestationDocument": "{\"ClusterName\":\"prod-cluster\",\"Namespace\":\"payments\",\"ServiceAccount\":\"checkout\"}",
              "TargetRoleArn": "arn:aws:iam::444455556666:role/checkout-role",
              "DurationSeconds": 60,
              "SessionDurationSeconds": 3600
            },
            "output": {
              "ProvidedContext": {
                "ProviderArn": "arn:aws:iam::444455556666:workload-identity-provider/provider-id",
                "ContextAssertion": "AQoDYXdzEXAMPLE..."
              },
              "Subject": "spiffe://example.org/payments/checkout",
              "Audience": "eks.amazonaws.com",
              "Expiration": "2026-11-27T18:01:00Z",
              "SessionExpiration": "2026-11-27T19:00:00Z"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sts/service/2011-06-15/sts-2011-06-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `AssumeRole`: `PackedPolicySize` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Replaced by SessionTokenUtilization.", since "2026-06-17").
- Deprecated: output members of the operation `AssumeRoleWithSAML`: `PackedPolicySize` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Replaced by SessionTokenUtilization.", since "2026-06-17").
- Deprecated: output members of the operation `AssumeRoleWithWebIdentity`: `PackedPolicySize` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Replaced by SessionTokenUtilization.", since "2026-06-17").
- Deprecated: output members of the operation `GetDelegatedAccessToken`: `PackedPolicySize` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. This field is not populated for GetDelegatedAccessToken.", since "2026-06-17").
- Deprecated: output members of the operation `GetFederationToken`: `PackedPolicySize` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Replaced by SessionTokenUtilization.", since "2026-06-17").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `AssumeRoleWithSAML`: `sts:AssumeRoleWithSAML` (linked to https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithSAML.html) | `AssumeRoleWithWebIdentity`: `sts:AssumeRoleWithWebIdentity` (linked to https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/sts/2011-06-15/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `AssumeRoleWithWebIdentityResponse.AssumedRoleUser` says "that you specified when you called AssumeRole."; this is the response of `AssumeRoleWithWebIdentity`, and `RoleSessionName` is a request parameter of that operation; the sentence is the text of `AssumeRoleResponse.AssumedRoleUser`, and the API Reference page repeats the model text. The AWS STS API Reference (AssumeRoleWithWebIdentity, `RoleSessionName`) (https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html, retrieved 2026-12-02) states "An identifier for the assumed role session.". The table keeps the model text.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sts/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
