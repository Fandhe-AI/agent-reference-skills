---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management operations (iam) (part 1/5)

## Signature / Usage

Operations of `iam` (sdkId `IAM`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptDelegationRequest`

- Accepts a delegation request, granting the requested temporary access.<br>Once the delegation request is accepted, it is eligible to send the exchange token to the partner. The [SendDelegationToken](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SendDelegationToken.html) API has to be explicitly called to send the delegation token.<br>At the time of acceptance, IAM records the details and the state of the identity that called this API. This is the identity that gets mapped to the delegated credential.<br>An accepted request may be rejected before the exchange token is sent to the partner.
- HTTP: `POST /` with `Action=AcceptDelegationRequest`
- CLI: `aws iam accept-delegation-request`
- boto3: `accept_delegation_request` (client `iam`)
- IAM actions: `iam:AcceptDelegationRequest`

Request (`AcceptDelegationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | yes | length 16..128; pattern `^[\w-]+$` | The unique identifier of the delegation request to accept. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `AcquireRole`

- Acquires an IAM role from the specified role template, creating the role if it does not already exist in the account. The role takes its configuration—including its name, path, trust policy, inline and managed policies, permissions boundary, tags, and maximum session duration—from the role template version that you specify. For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide.<br>If the template version defines parameters, use the `ReplacementValues` parameter to supply the values that the service substitutes into the role during creation.
- HTTP: `POST /` with `Action=AcquireRole`
- CLI: `aws iam acquire-role`
- boto3: `acquire_role` (client `iam`)
- IAM actions: `iam:AttachRolePolicy`, `iam:CreateRole`, `iam:GetRole`, `iam:GetRoleTemplateVersion`, `iam:PutRolePermissionsBoundary`, `iam:PutRolePolicy`, `iam:TagRole`

Request (`AcquireRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the role template to create the role from.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `TemplateMinorVersion` | integer | no |  | The minor version of the role template to use. If you do not specify a minor version, the service uses the template's default minor version. |
| `ReplacementValues` | map<string, [ReplacementValueEntry](shapes-1.md#replacementvalueentry)> | no | length 0..30 | A map of values to substitute for the parameters that are defined in the role template version. Each key is a parameter name from the template, and each value is a structure that contains the replacement values for that parameter. |

Response (`AcquireRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Role` | [Role](shapes-1.md#role) |  | A structure that contains details about the IAM role that `AcquireRole` created or returned. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NameConflictException`](shapes-1.md#nameconflictexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`RoleModifiedException`](shapes-1.md#rolemodifiedexception), [`RoleTemplateDisabledException`](shapes-1.md#roletemplatedisabledexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `AddClientIDToOpenIDConnectProvider`

- Adds a new client ID (also known as audience) to the list of client IDs already registered for the specified IAM OpenID Connect (OIDC) provider resource.<br>This operation is idempotent; it does not fail or return an error if you add an existing client ID to the provider.
- HTTP: `POST /` with `Action=AddClientIDToOpenIDConnectProvider`
- CLI: `aws iam add-client-id-to-open-id-connect-provider`
- boto3: `add_client_id_to_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:AddClientIDToOpenIDConnectProvider`

Request (`AddClientIDToOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM OpenID Connect (OIDC) provider resource to add the client ID to. You can get a list of OIDC provider ARNs by using the [ListOpenIDConnectProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html) operation. |
| `ClientID` | string | yes | length 1..255 | The client ID (also known as audience) to add to the IAM OpenID Connect provider resource. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `AddClientIDToOpenIDConnectProvider`, lines 4331-4338 of the model file, verbatim): To add a client ID (audience) to an Open-ID Connect (OIDC) provider

```json
          {
            "title": "To add a client ID (audience) to an Open-ID Connect (OIDC) provider",
            "documentation": "The following add-client-id-to-open-id-connect-provider command adds the client ID my-application-ID to the OIDC provider named server.example.com:",
            "input": {
              "ClientID": "my-application-ID",
              "OpenIDConnectProviderArn": "arn:aws:iam::123456789012:oidc-provider/server.example.com"
            }
          }
```

### `AddRoleToInstanceProfile`

- Adds the specified IAM role to the specified instance profile. An instance profile can contain only one role, and this quota cannot be increased. You can remove the existing role and then add a different role to an instance profile. You must then wait for the change to appear across all of Amazon Web Services because of [eventual consistency](https://en.wikipedia.org/wiki/Eventual_consistency). To force the change, you must [disassociate the instance profile](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisassociateIamInstanceProfile.html) and then [associate the instance profile](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AssociateIamInstanceProfile.html), or you can stop your instance and then restart it.<br>Note:<br>The caller of this operation must be granted the `PassRole` permission on the IAM role by a permissions policy.<br>Important:<br>When using the [iam:AssociatedResourceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#available-keys-for-iam) condition in a policy to restrict the [PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) IAM action, special considerations apply if the policy is intended to define access for the `AddRoleToInstanceProfile` action. In this case, you cannot specify a Region or instance ID in the EC2 instance ARN. The ARN value must be `arn:aws:ec2:*:CallerAccountId:instance/*`. Using any other ARN value may lead to unexpected evaluation results.<br>For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide. For more information about instance profiles, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=AddRoleToInstanceProfile`
- CLI: `aws iam add-role-to-instance-profile`
- boto3: `add_role_to_instance_profile` (client `iam`)
- IAM actions: `iam:AddRoleToInstanceProfile`, `iam:PassRole`

Request (`AddRoleToInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the instance profile to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to add.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `AddRoleToInstanceProfile`, lines 4392-4399 of the model file, verbatim): To add a role to an instance profile

```json
          {
            "title": "To add a role to an instance profile",
            "documentation": "The following command adds the role named S3Access to the instance profile named Webserver:",
            "input": {
              "RoleName": "S3Access",
              "InstanceProfileName": "Webserver"
            }
          }
```

### `AddUserToGroup`

- Adds the specified user to the specified group.
- HTTP: `POST /` with `Action=AddUserToGroup`
- CLI: `aws iam add-user-to-group`
- boto3: `add_user_to_group` (client `iam`)
- IAM actions: `iam:AddUserToGroup`

Request (`AddUserToGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group to update.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to add.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `AddUserToGroup`, lines 4447-4454 of the model file, verbatim): To add a user to an IAM group

```json
          {
            "title": "To add a user to an IAM group",
            "documentation": "The following command adds an IAM user named Bob to the IAM group named Admins:",
            "input": {
              "UserName": "Bob",
              "GroupName": "Admins"
            }
          }
```

### `AssociateDelegationRequest`

- Associates a delegation request with the current identity.<br>If the partner that created the delegation request has specified the owner account during creation, only an identity from that owner account can call the `AssociateDelegationRequest` API for the specified delegation request. Once the `AssociateDelegationRequest` API call is successful, the ARN of the current calling identity will be stored as the `ownerId` of the request.<br>If the partner that created the delegation request has not specified the owner account during creation, any caller from any account can call the `AssociateDelegationRequest` API for the delegation request. Once this API call is successful, the ARN of the current calling identity will be stored as the `ownerId` and the Amazon Web Services account ID of the current calling identity will be stored as the `ownerAccount` of the request.<br>For more details, see [Managing Permissions for Delegation Requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html#temporary-delegation-managing-permissions).
- HTTP: `POST /` with `Action=AssociateDelegationRequest`
- CLI: `aws iam associate-delegation-request`
- boto3: `associate_delegation_request` (client `iam`)
- IAM actions: `iam:AssociateDelegationRequest`

Request (`AssociateDelegationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DelegationRequestId` | string | yes | length 16..128; pattern `^[\w-]+$` | The unique identifier of the delegation request to associate. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `AttachGroupPolicy`

- Attaches the specified managed policy to the specified IAM group.<br>You use this operation to attach a managed policy to a group. To embed an inline policy in a group, use [`PutGroupPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutGroupPolicy.html).<br>As a best practice, you can validate your IAM policies. To learn more, see [Validating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html) in the IAM User Guide.<br>For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=AttachGroupPolicy`
- CLI: `aws iam attach-group-policy`
- boto3: `attach_group_policy` (client `iam`)
- IAM actions: `iam:AttachGroupPolicy`

Request (`AttachGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the group to attach the policy to.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to attach.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PolicyNotAttachableException`](shapes-1.md#policynotattachableexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `AttachGroupPolicy`, lines 4555-4562 of the model file, verbatim): To attach a managed policy to an IAM group

```json
          {
            "title": "To attach a managed policy to an IAM group",
            "documentation": "The following command attaches the AWS managed policy named ReadOnlyAccess to the IAM group named Finance.",
            "input": {
              "GroupName": "Finance",
              "PolicyArn": "arn:aws:iam::aws:policy/ReadOnlyAccess"
            }
          }
```

### `AttachRolePolicy`

- Attaches the specified managed policy to the specified IAM role. When you attach a managed policy to a role, the managed policy becomes part of the role's permission (access) policy.<br>Note:<br>You cannot use a managed policy as the role's trust policy. The role's trust policy is created at the same time as the role, using [`CreateRole`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html). You can update a role's trust policy using [`UpdateAssumerolePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateAssumeRolePolicy.html).<br>Use this operation to attach a managed policy to a role. To embed an inline policy in a role, use [`PutRolePolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html). For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.<br>As a best practice, you can validate your IAM policies. To learn more, see [Validating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=AttachRolePolicy`
- CLI: `aws iam attach-role-policy`
- boto3: `attach_role_policy` (client `iam`)
- IAM actions: `iam:AttachRolePolicy`

Request (`AttachRolePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the role to attach the policy to.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to attach.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PolicyNotAttachableException`](shapes-1.md#policynotattachableexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `AttachRolePolicy`, lines 4619-4626 of the model file, verbatim): To attach a managed policy to an IAM role

```json
          {
            "title": "To attach a managed policy to an IAM role",
            "documentation": "The following command attaches the AWS managed policy named ReadOnlyAccess to the IAM role named ReadOnlyRole.",
            "input": {
              "RoleName": "ReadOnlyRole",
              "PolicyArn": "arn:aws:iam::aws:policy/ReadOnlyAccess"
            }
          }
```

### `AttachUserPolicy`

- Attaches the specified managed policy to the specified user.<br>You use this operation to attach a managed policy to a user. To embed an inline policy in a user, use [`PutUserPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutUserPolicy.html).<br>As a best practice, you can validate your IAM policies. To learn more, see [Validating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html) in the IAM User Guide.<br>For more information about policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=AttachUserPolicy`
- CLI: `aws iam attach-user-policy`
- boto3: `attach_user_policy` (client `iam`)
- IAM actions: `iam:AttachUserPolicy`

Request (`AttachUserPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM user to attach the policy to.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to attach.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PolicyNotAttachableException`](shapes-1.md#policynotattachableexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `AttachUserPolicy`, lines 4680-4687 of the model file, verbatim): To attach a managed policy to an IAM user

```json
          {
            "title": "To attach a managed policy to an IAM user",
            "documentation": "The following command attaches the AWS managed policy named AdministratorAccess to the IAM user named Alice.",
            "input": {
              "UserName": "Alice",
              "PolicyArn": "arn:aws:iam::aws:policy/AdministratorAccess"
            }
          }
```

### `ChangePassword`

- Changes the password of the IAM user who is calling this operation. This operation can be performed using the CLI, the Amazon Web Services API, or the My Security Credentials page in the Amazon Web Services Management Console. The Amazon Web Services account root user password is not affected by this operation.<br>Use [UpdateLoginProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateLoginProfile.html) to use the CLI, the Amazon Web Services API, or the Users page in the IAM console to change the password for any IAM user. For more information about modifying passwords, see [Managing passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_ManagingLogins.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=ChangePassword`
- CLI: `aws iam change-password`
- boto3: `change_password` (client `iam`)
- IAM actions: `iam:ChangePassword`

Request (`ChangePasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OldPassword` | string | yes | length 1..128; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | The IAM user's current password. |
| `NewPassword` | string | yes | length 1..128; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | The new password. The new password must conform to the Amazon Web Services account's password policy, if one exists.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of characters. That string can include almost any printable ASCII character from the space (`\u0020`) through the end of the ASCII character range (`\u00FF`). You can also include the tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) characters. Any of these characters are valid in a password. However, many tools, such as the Amazon Web Services Management Console, might restrict the ability to type certain characters because they have special meaning within that tool. |

Response: none

Errors: [`EntityTemporarilyUnmodifiableException`](shapes-1.md#entitytemporarilyunmodifiableexception), [`InvalidUserTypeException`](shapes-1.md#invalidusertypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PasswordPolicyViolationException`](shapes-1.md#passwordpolicyviolationexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateAccessKey`

- Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for the specified user. The default status for new keys is `Active`.<br>If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials. This is true even if the Amazon Web Services account has no associated users.<br>For information about quotas on the number of keys you can create, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.<br>Important:<br>To ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and user creation. You must save the key (for example, in a text file) if you want to be able to access it again. If a secret key is lost, you can delete the access keys for the associated user and then create new keys.
- HTTP: `POST /` with `Action=CreateAccessKey`
- CLI: `aws iam create-access-key`
- boto3: `create_access_key` (client `iam`)
- IAM actions: `iam:CreateAccessKey`

Request (`CreateAccessKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM user that the new key will belong to.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response (`CreateAccessKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessKey` | [AccessKey](shapes-1.md#accesskey) |  | A structure with details about the access key. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateAccessKey`, lines 5130-5145 of the model file, verbatim): To create an access key for an IAM user

```json
          {
            "title": "To create an access key for an IAM user",
            "documentation": "The following command creates an access key (access key ID and secret access key) for the IAM user named Bob.",
            "input": {
              "UserName": "Bob"
            },
            "output": {
              "AccessKey": {
                "UserName": "Bob",
                "Status": "Active",
                "CreateDate": "2015-03-09T18:39:23.411Z",
                "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzEXAMPLEKEY",
                "AccessKeyId": "AKIAIOSFODNN7EXAMPLE"
              }
            }
          }
```

### `CreateAccountAlias`

- Creates an alias for your Amazon Web Services account. For information about using an Amazon Web Services account alias, see [Creating, deleting, and listing an Amazon Web Services account alias](https://docs.aws.amazon.com/signin/latest/userguide/CreateAccountAlias.html) in the Amazon Web Services Sign-In User Guide.
- HTTP: `POST /` with `Action=CreateAccountAlias`
- CLI: `aws iam create-account-alias`
- boto3: `create_account_alias` (client `iam`)
- IAM actions: `iam:CreateAccountAlias`

Request (`CreateAccountAliasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountAlias` | string | yes | length 3..63; pattern `^[a-z0-9]([a-z0-9]\|-(?!-)){1,61}[a-z0-9]$` | The account alias to create.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of lowercase letters, digits, and dashes. You cannot start or finish with a dash, nor can you have two dashes in a row. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateAccountAlias`, lines 5204-5210 of the model file, verbatim): To create an account alias

```json
          {
            "title": "To create an account alias",
            "documentation": "The following command associates the alias examplecorp to your AWS account.",
            "input": {
              "AccountAlias": "examplecorp"
            }
          }
```

### `CreateDelegationRequest`

- Creates an IAM delegation request for temporary access delegation.<br>This API is not available for general use. In order to use this API, a caller first need to go through an onboarding process described in the [partner onboarding documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation-partner-guide.html).
- HTTP: `POST /` with `Action=CreateDelegationRequest`
- CLI: `aws iam create-delegation-request`
- boto3: `create_delegation_request` (client `iam`)
- IAM actions: `iam:CreateDelegationRequest`

Request (`CreateDelegationRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerAccountId` | string | no | pattern `^\d{12}$` | The Amazon Web Services account ID this delegation request is targeted to.<br>If the account ID is not known, this parameter can be omitted, resulting in a request that can be associated by any account. If the account ID passed, then the created delegation request can only be associated with an identity of that target account. |
| `Description` | string | yes | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A description of the delegation request. |
| `Permissions` | [DelegationPermission](shapes-1.md#delegationpermission) | yes |  | The permissions to be delegated in this delegation request. |
| `RequestMessage` | string | no | length 0..200; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A message explaining the reason for the delegation request.<br>Requesters can utilize this field to add a custom note to the delegation request. This field is different from the description such that this is to be utilized for a custom messaging on a case-by-case basis.<br>For example, if the current delegation request is in response to a previous request being rejected, this explanation can be added to the request via this field. |
| `RequestorWorkflowId` | string | yes | length 5..400; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+$` | The workflow ID associated with the requestor.<br>This is the unique identifier on the partner side that can be used to track the progress of the request.<br>IAM maintains a uniqueness check on this workflow id for each request - if a workflow id for an existing request is passed, this API call will fail. |
| `RedirectUrl` | string | no | length 1..255; pattern `^http(s?)://[a-zA-Z0-9._/-]*(\?[a-zA-Z0-9._=&-]*)?(#[a-zA-Z0-9._/-]*)?$` | The URL to redirect to after the delegation request is processed.<br>This URL is used by the IAM console to show a link to the customer to re-load the partner workflow. |
| `NotificationChannel` | string | yes | length 2..400; pattern `^[a-zA-Z0-9:_.-]+$` | The notification channel for updates about the delegation request.<br>At this time,only SNS topic ARNs are accepted for notification. This topic ARN must have a resource policy granting `SNS:Publish` permission to the IAM service principal (`iam.amazonaws.com`). See [partner onboarding documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation-partner-guide.html) for more details. |
| `SessionDuration` | integer | yes | range 300..43200 | The duration for which the delegated session should remain active, in seconds.<br>The active time window for the session starts when the customer calls the [SendDelegationToken](https://docs.aws.amazon.com/IAM/latest/APIReference/API_SendDelegationToken.html) API. |
| `OnlySendByOwner` | boolean | no | model default `false` | Specifies whether the delegation token should only be sent by the owner.<br>This flag prevents any party other than the owner from calling `SendDelegationToken` API for this delegation request. This behavior becomes useful when the delegation request owner needs to be present for subsequent partner interactions, but the delegation request was sent to a more privileged user for approval due to the owner lacking sufficient delegation permissions. |

Response (`CreateDelegationRequestResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConsoleDeepLink` | string | length 1..255 | A deep link URL to the Amazon Web Services Management Console for managing the delegation request.<br>For a console based workflow, partners should redirect the customer to this URL. If the customer is not logged in to any Amazon Web Services account, the Amazon Web Services workflow will automatically direct the customer to log in and then display the delegation request approval page. |
| `DelegationRequestId` | string | length 16..128; pattern `^[\w-]+$` | The unique identifier for the created delegation request. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateGroup`

- Creates a new group.<br>For information about the number of groups you can create, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreateGroup`
- CLI: `aws iam create-group`
- boto3: `create_group` (client `iam`)
- IAM actions: `iam:CreateGroup`

Request (`CreateGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the group. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the group to create. Do not include the path in this value.<br>IAM user, group, role, and policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource". |

Response (`CreateGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Group` | [Group](shapes-1.md#group) |  | A structure containing details about the new group. |

Errors: [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateGroup`, lines 5371-5386 of the model file, verbatim): To create an IAM group

```json
          {
            "title": "To create an IAM group",
            "documentation": "The following command creates an IAM group named Admins.",
            "input": {
              "GroupName": "Admins"
            },
            "output": {
              "Group": {
                "Path": "/",
                "CreateDate": "2015-03-09T20:30:24.940Z",
                "GroupId": "AIDGPMS9RO4H3FEXAMPLE",
                "Arn": "arn:aws:iam::123456789012:group/Admins",
                "GroupName": "Admins"
              }
            }
          }
```

### `CreateInstanceProfile`

- Creates a new instance profile. For information about instance profiles, see [Using roles for applications on Amazon EC2](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html) in the IAM User Guide, and [Instance profiles](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html#ec2-instance-profile) in the Amazon EC2 User Guide.<br>For information about the number of instance profiles you can create, see [IAM object quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreateInstanceProfile`
- CLI: `aws iam create-instance-profile`
- boto3: `create_instance_profile` (client `iam`)
- IAM actions: `iam:CreateInstanceProfile`, `iam:TagInstanceProfile`

Request (`CreateInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the instance profile to create.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the instance profile. For more information about paths, see [IAM Identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the newly created IAM instance profile. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`CreateInstanceProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | A structure containing details about the new instance profile. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateInstanceProfile`, lines 5455-5471 of the model file, verbatim): To create an instance profile

```json
          {
            "title": "To create an instance profile",
            "documentation": "The following command creates an instance profile named Webserver that is ready to have a role attached and then be associated with an EC2 instance.",
            "input": {
              "InstanceProfileName": "Webserver"
            },
            "output": {
              "InstanceProfile": {
                "InstanceProfileId": "AIPAJMBYC7DLSPEXAMPLE",
                "Roles": [],
                "CreateDate": "2015-03-09T20:33:19.626Z",
                "InstanceProfileName": "Webserver",
                "Path": "/",
                "Arn": "arn:aws:iam::123456789012:instance-profile/Webserver"
              }
            }
          }
```

### `CreateLoginProfile`

- Creates a password for the specified IAM user. A password allows an IAM user to access Amazon Web Services services through the Amazon Web Services Management Console.<br>You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to create a password for any IAM user. Use [ChangePassword](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ChangePassword.html) to update your own existing password in the My Security Credentials page in the Amazon Web Services Management Console.<br>For more information about managing passwords, see [Managing passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_ManagingLogins.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreateLoginProfile`
- CLI: `aws iam create-login-profile`
- boto3: `create_login_profile` (client `iam`)
- IAM actions: `iam:CreateLoginProfile`

Request (`CreateLoginProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user to create a password for. The user must already exist.<br>This parameter is optional. If no user name is included, it defaults to the principal making the request. When you make this request with root user credentials, you must use an [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) session to omit the user name.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Password` | string | no | length 1..128; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | The new password for the user.<br>This parameter must be omitted when you make the request with an [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) session. It is required in all other cases.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of characters. That string can include almost any printable ASCII character from the space (`\u0020`) through the end of the ASCII character range (`\u00FF`). You can also include the tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) characters. Any of these characters are valid in a password. However, many tools, such as the Amazon Web Services Management Console, might restrict the ability to type certain characters because they have special meaning within that tool. |
| `PasswordResetRequired` | boolean | no | model default `false` | Specifies whether the user is required to set a new password on next sign-in. |
| `MaxSigninSessionDuration` | integer | no | range 3600..7776000 | The maximum duration (in seconds) of an Amazon Web Services Sign-In session that uses this login profile, which is the IAM user's user name and password. This setting can have a value from 1 hour (3600 seconds) to 90 days (7776000 seconds), inclusive. If you do not specify a value, the setting remains unset and the existing sign-in session behavior applies.<br>This setting applies only to sessions created through OAuth-based flows (`signin:CreateOAuth2Token`). It does not affect Amazon Web Services Management Console browser sessions or traditional STS sessions.<br>Note:<br>This setting is not supported for the root user. |

Response (`CreateLoginProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoginProfile` | [LoginProfile](shapes-1.md#loginprofile) |  | A structure containing the user name and password create date. |

Errors: [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`PasswordPolicyViolationException`](shapes-1.md#passwordpolicyviolationexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateOpenIDConnectProvider`

- Creates an IAM entity to describe an identity provider (IdP) that supports [OpenID Connect (OIDC)](http://openid.net/connect/).<br>The OIDC provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy establishes a trust relationship between Amazon Web Services and the OIDC provider.<br>If you are using an OIDC identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity provider. These OIDC identity providers are already built-in to Amazon Web Services and are available for your use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see [Creating a role for web identity or OpenID connect federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp_oidc.html) in the IAM User Guide.<br>When you create the IAM OIDC provider, you specify the following:<br>- The URL of the OIDC identity provider (IdP) to trust<br>- A list of client IDs (also known as audiences) that identify the application or applications allowed to authenticate using the OIDC provider<br>- A list of tags that are attached to the specified IAM OIDC provider<br>- A list of thumbprints of one or more server certificates that the IdP uses<br>- A trusted identity propagation context provider that defines how the subject is derived and how keys from the provider's token are mapped into trusted context keys. Specifying a context provider enables trusted identity propagation for the provider. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html).<br>- The ARN of an IAM Identity Center instance to associate with the OIDC provider. If you specify an IAM Identity Center instance, you must also specify a context provider.<br>You get the URL, client IDs, and thumbprints from the OIDC IdP you want to use to access Amazon Web Services.<br>Note:<br>Amazon Web Services secures communication with OIDC identity providers (IdPs) using our library of trusted root certificate authorities (CAs) to verify the JSON Web Key Set (JWKS) endpoint's TLS certificate. If your OIDC IdP relies on a certificate that is not signed by one of these trusted CAs, only then we secure communication using the thumbprints set in the IdP's configuration.<br>Note:<br>The trust for the OIDC provider is derived from the IAM provider that this operation creates. Therefore, it is best to limit access to the [CreateOpenIDConnectProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateOpenIDConnectProvider.html) operation to highly privileged users.<br>To control who can configure trusted identity propagation on an OIDC provider, use the [iam:EnableIdentityPropagation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityPropagation), [iam:EnableIdentityCenterAssociation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityCenterAssociation), [iam:RequestIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityProviderIssuers), [iam:ResourceIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityProviderIssuers), [iam:RequestIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityCenterInstanceArn), and [iam:ResourceIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityCenterInstanceArn) condition keys in IAM policies. The `Request` keys contain the values in the request. The `Resource` keys contain the values stored on the provider.
- HTTP: `POST /` with `Action=CreateOpenIDConnectProvider`
- CLI: `aws iam create-open-id-connect-provider`
- boto3: `create_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:CreateOpenIDConnectProvider`, `iam:TagOpenIDConnectProvider`

Request (`CreateOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | yes | length 1..255 | The URL of the identity provider. The URL must begin with `https://` and should correspond to the `iss` claim in the provider's OpenID Connect ID tokens. Per the OIDC standard, path components are allowed but query parameters are not. Typically the URL consists of only a hostname, like `https://server.example.org` or `https://example.com`. The URL should not contain a port number.<br>You cannot register the same provider multiple times in a single Amazon Web Services account. If you try to submit a URL that has already been used for an OpenID Connect provider in the Amazon Web Services account, you will get an error. |
| `ClientIDList` | list<string> | no |  | Provides a list of client IDs, also known as audiences. When a mobile or web app registers with an OpenID Connect provider, they establish a value that identifies the application. This is the value that's sent as the `client_id` parameter on OAuth requests.<br>You can register multiple client IDs with the same provider. For example, you might have multiple applications that use the same OIDC provider. You cannot register more than 100 client IDs with a single IAM OIDC provider.<br>There is no defined format for a client ID. The `CreateOpenIDConnectProviderRequest` operation accepts client IDs up to 255 characters long. |
| `ThumbprintList` | list<string> | no |  | A list of server certificate thumbprints for the OpenID Connect (OIDC) identity provider's server certificates. Typically this list includes only one entry. However, IAM lets you have up to five thumbprints for an OIDC provider. This lets you maintain multiple thumbprints if the identity provider is rotating certificates.<br>This parameter is optional. If it is not included, IAM will retrieve and use the top intermediate certificate authority (CA) thumbprint of the OpenID Connect identity provider server certificate.<br>The server certificate thumbprint is the hex-encoded SHA-1 hash value of the X.509 certificate used by the domain where the OpenID Connect provider makes its keys available. It is always a 40-character string.<br>For example, assume that the OIDC provider is `server.example.com` and the provider stores its keys at https://keys.server.example.com/openid-connect. In that case, the thumbprint string would be the hex-encoded SHA-1 hash value of the certificate used by `https://keys.server.example.com.`<br>For more information about obtaining the OIDC provider thumbprint, see [Obtaining the thumbprint for an OpenID Connect provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/identity-providers-oidc-obtain-thumbprint.html) in the IAM user Guide.<br>Note:<br>If your OIDC provider's discovery endpoint and JWKS endpoint (`jwks_uri`) use different certificates or hosts, include the thumbprints for both endpoints in this list. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new IAM OpenID Connect (OIDC) provider. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |
| `ContextProvider` | [ContextProvider](shapes-1.md#contextprovider) | no |  | The trusted identity propagation context provider configuration to associate with the OpenID Connect (OIDC) provider. The context provider defines how the subject is derived and how keys from the provider's token are mapped into trusted context keys. Specifying a context provider enables trusted identity propagation for the provider. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html). |
| `IdentityCenterInstanceArn` | string | no | length 10..1224 | The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the OpenID Connect (OIDC) provider. If you specify this parameter, you must also specify `ContextProvider`.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference. |

Response (`CreateOpenIDConnectProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpenIDConnectProviderArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the new IAM OpenID Connect provider that is created. For more information, see [OpenIDConnectProviderListEntry](https://docs.aws.amazon.com/IAM/latest/APIReference/API_OpenIDConnectProviderListEntry.html). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | A list of tags that are attached to the new IAM OIDC provider. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`OpenIdIdpCommunicationErrorException`](shapes-1.md#openididpcommunicationerrorexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateOpenIDConnectProvider`, lines 5645-5660 of the model file, verbatim): To create an instance profile

```json
          {
            "title": "To create an instance profile",
            "documentation": "The following example defines a new OIDC provider in IAM with a client ID of my-application-id and pointing at the server with a URL of https://server.example.com.",
            "input": {
              "ClientIDList": [
                "my-application-id"
              ],
              "ThumbprintList": [
                "3768084dfb3d2b68b7897bf5f565da8efEXAMPLE"
              ],
              "Url": "https://server.example.com"
            },
            "output": {
              "OpenIDConnectProviderArn": "arn:aws:iam::123456789012:oidc-provider/server.example.com"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateOpenIDConnectProvider`, lines 5661-5687 of the model file, verbatim): To create an OIDC provider with trusted identity propagation

```json
          {
            "title": "To create an OIDC provider with trusted identity propagation",
            "documentation": "The following example creates an OIDC provider with a context provider that uses the sub claim as the subject and maps the department claim to a trusted context key. It also associates an IAM Identity Center instance with the provider.",
            "input": {
              "ClientIDList": [
                "my-application-id"
              ],
              "ThumbprintList": [
                "3768084dfb3d2b68b7897bf5f565da8efEXAMPLE"
              ],
              "Url": "https://server.example.com",
              "ContextProvider": {
                "SubjectSourceKey": "sub",
                "SubjectTypeValue": "user",
                "KeyDefinitionList": [
                  {
                    "SourceKey": "department",
                    "TargetKey": "department"
                  }
                ]
              },
              "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
            },
            "output": {
              "OpenIDConnectProviderArn": "arn:aws:iam::123456789012:oidc-provider/server.example.com"
            }
          }
```

### `CreatePolicy`

- Creates a new managed policy for your Amazon Web Services account.<br>This operation creates a policy version with a version identifier of `v1` and sets v1 as the policy's default version. For more information about policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide.<br>As a best practice, you can validate your IAM policies. To learn more, see [Validating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html) in the IAM User Guide.<br>For more information about managed policies in general, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreatePolicy`
- CLI: `aws iam create-policy`
- boto3: `create_policy` (client `iam`)
- IAM actions: `iam:CreatePolicy`, `iam:TagPolicy`

Request (`CreatePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The friendly name of the policy.<br>IAM user, group, role, and policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource". |
| `Path` | string | no | length 1..512; pattern `^((/[A-Za-z0-9\.,\+@=_-]+)*)/$` | The path for the policy.<br>For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters.<br>Note:<br>You cannot use an asterisk (\*) in the path name. |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON policy document that you want to use as the content for the new policy.<br>You must provide policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>To learn more about JSON policy grammar, see [Grammar of the IAM JSON policy language](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_grammar.html) in the IAM User Guide.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `Description` | string | no | length 0..1000 | A friendly description of the policy.<br>Typically used to store information about the permissions defined in the policy. For example, "Grants access to production DynamoDB tables."<br>The policy description is immutable. After a value is assigned, it cannot be changed. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new IAM customer managed policy. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`CreatePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | A structure containing details about the new policy. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreatePolicyVersion`

- Creates a new version of the specified managed policy. To update a managed policy, you create a new policy version. A managed policy can have up to five versions. If the policy has five versions, you must delete an existing version using [DeletePolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeletePolicyVersion.html) before you create a new version.<br>Optionally, you can set the new version as the policy's default version. The default version is the version that is in effect for the IAM users, groups, and roles to which the policy is attached.<br>For more information about managed policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreatePolicyVersion`
- CLI: `aws iam create-policy-version`
- boto3: `create_policy_version` (client `iam`)
- IAM actions: `iam:CreatePolicyVersion`

Request (`CreatePolicyVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy to which you want to add a new version.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `PolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON policy document that you want to use as the content for this new version of the policy.<br>You must provide policies in JSON format in IAM. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The maximum length of the policy document that you can pass in this operation, including whitespace, is listed below. To view the maximum character counts of a managed policy with no whitespaces, see [IAM and STS character quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html#reference_iam-quotas-entity-length).<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) |
| `SetAsDefault` | boolean | no | model default `false` | Specifies whether to set this version as the policy's default version.<br>When this parameter is `true`, the new policy version becomes the operative version. That is, it becomes the version that is in effect for the IAM users, groups, and roles that the policy is attached to.<br>For more information about managed policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide. |

Response (`CreatePolicyVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyVersion` | [PolicyVersion](shapes-1.md#policyversion) |  | A structure containing details about the new policy version. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateRole`

- Creates a new role for your Amazon Web Services account.<br>For more information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) in the IAM User Guide. For information about quotas for role names and the number of roles you can create, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreateRole`
- CLI: `aws iam create-role`
- boto3: `create_role` (client `iam`)
- IAM actions: `iam:CreateRole`, `iam:TagRole`

Request (`CreateRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path to the role. For more information about paths, see [IAM Identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to create.<br>IAM user, group, role, and policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource".<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `AssumeRolePolicyDocument` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The trust relationship policy document that grants an entity permission to assume the role.<br>In IAM, you must provide a JSON policy that has been converted to a string. However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format. CloudFormation always converts a YAML policy to JSON format before submitting it to IAM.<br>The [regex pattern](http://wikipedia.org/wiki/regex) used to validate this parameter is a string of characters consisting of the following:<br>- Any printable ASCII character ranging from the space character (`\u0020`) through the end of the ASCII character range<br>- The printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`)<br>- The special characters tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`)<br>Upon success, the response includes the same trust policy in JSON format. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | A description of the role. |
| `MaxSessionDuration` | integer | no | range 3600..43200 | The maximum session duration (in seconds) that you want to set for the specified role. If you do not specify a value for this setting, the default value of one hour is applied. This setting can have a value from 1 hour to 12 hours.<br>Anyone who assumes the role from the CLI or API can use the `DurationSeconds` API parameter or the `duration-seconds` CLI parameter to request a longer session. The `MaxSessionDuration` setting determines the maximum duration that can be requested using the `DurationSeconds` parameter. If users don't specify a value for the `DurationSeconds` parameter, their security credentials are valid for one hour by default. This applies when you use the `AssumeRole*` API operations or the `assume-role*` CLI operations but does not apply when you use those operations to create a console URL. For more information, see [Using IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use.html) in the IAM User Guide. |
| `MaxSigninSessionDuration` | integer | no | range 3600..7776000 | The maximum Amazon Web Services Sign-In duration (in seconds) for users who authenticate with the specified role through OAuth-based flows (`signin:CreateOAuth2Token`), such as the AWS CLI (`aws login`), Amazon Web Services SDKs, and MCP clients. This setting does not affect Amazon Web Services Management Console browser sessions or traditional STS sessions. This setting can have a value from 1 hour (3600 seconds) to 90 days (7776000 seconds), inclusive. This setting is independent of `MaxSessionDuration`. If this parameter is not set, the default session duration equals the role's `MaxSessionDuration`. |
| `PermissionsBoundary` | string | no | length 20..2048 | The ARN of the managed policy that is used to set the permissions boundary for the role.<br>A permissions boundary policy defines the maximum permissions that identity-based policies can grant to an entity, but does not grant permissions. Permissions boundaries do not define the maximum permissions that a resource-based policy can grant to an entity. To learn more, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.<br>For more information about policy types, see [Policy types](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policy-types) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new role. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`CreateRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Role` | [Role](shapes-1.md#role) |  | A structure containing details about the new role. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateRole`, lines 5948-5966 of the model file, verbatim): To create an IAM role

```json
          {
            "title": "To create an IAM role",
            "documentation": "The following command creates a role named Test-Role and attaches a trust policy that you must convert from JSON to a string. Upon success, the response includes the same policy as a URL-encoded JSON string.",
            "input": {
              "AssumeRolePolicyDocument": "<Stringified-JSON>",
              "Path": "/",
              "RoleName": "Test-Role"
            },
            "output": {
              "Role": {
                "Arn": "arn:aws:iam::123456789012:role/Test-Role",
                "AssumeRolePolicyDocument": "<URL-encoded-JSON>",
                "CreateDate": "2013-06-07T20:43:32.821Z",
                "Path": "/",
                "RoleId": "AKIAIOSFODNN7EXAMPLE",
                "RoleName": "Test-Role"
              }
            }
          }
```

### `CreateSAMLProvider`

- Creates an IAM resource that describes an identity provider (IdP) that supports SAML 2.0.<br>The SAML provider resource that you create with this operation can be used as a principal in an IAM role's trust policy. Such a policy can enable federated users who sign in using the SAML IdP to assume the role. You can create an IAM role that supports Web-based single sign-on (SSO) to the Amazon Web Services Management Console or one that supports API access to Amazon Web Services.<br>When you create the SAML provider resource, you upload a SAML metadata document that you get from your IdP. That document includes the issuer's name, expiration information, and keys that can be used to validate the SAML authentication response (assertions) that the IdP sends. You must generate the metadata document using the identity management software that is used as your organization's IdP.<br>Note:<br>This operation requires [Signature Version 4](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).<br>For more information, see [Enabling SAML 2.0 federated users to access the Amazon Web Services Management Console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-saml.html) and [About SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html) in the IAM User Guide.<br>To control who can configure trusted identity propagation on a SAML provider, use the [iam:EnableIdentityPropagation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityPropagation), [iam:EnableIdentityCenterAssociation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_EnableIdentityCenterAssociation), [iam:RequestIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityProviderIssuers), [iam:ResourceIdentityProviderIssuers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityProviderIssuers), [iam:RequestIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_RequestIdentityCenterInstanceArn), and [iam:ResourceIdentityCenterInstanceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_ResourceIdentityCenterInstanceArn) condition keys in IAM policies. The `Request` keys contain the values in the request. The `Resource` keys contain the values stored on the provider.
- HTTP: `POST /` with `Action=CreateSAMLProvider`
- CLI: `aws iam create-saml-provider`
- boto3: `create_saml_provider` (client `iam`)
- IAM actions: `iam:CreateSAMLProvider`, `iam:TagSAMLProvider`

Request (`CreateSAMLProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLMetadataDocument` | string | yes | length 1000..10000000 | An XML document generated by an identity provider (IdP) that supports SAML 2.0. The document includes the issuer's name, expiration information, and keys that can be used to validate the SAML authentication response (assertions) that are received from the IdP. You must generate the metadata document using the identity management software that is used as your organization's IdP.<br>For more information, see [About SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html) in the IAM User Guide |
| `Name` | string | yes | length 1..128; pattern `^[\w._-]+$` | The name of the provider to create.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new IAM SAML provider. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |
| `AssertionEncryptionMode` | [assertionEncryptionModeType](shapes-1.md#assertionencryptionmodetype) | no |  | Specifies the encryption setting for the SAML provider. |
| `AddPrivateKey` | string | no | length 1..16384; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$`; sensitive | The private key generated from your external identity provider. The private key must be a .pem file that uses AES-GCM or AES-CBC encryption algorithm to decrypt SAML assertions. |
| `ContextProvider` | [ContextProvider](shapes-1.md#contextprovider) | no |  | The trusted identity propagation context provider configuration to associate with the SAML provider. The context provider defines how the subject is derived and how keys from the provider's SAML assertion are mapped into trusted context keys. Specifying a context provider enables trusted identity propagation for the provider. For more information, see [ContextProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html). |
| `IdentityCenterInstanceArn` | string | no | length 10..1224 | The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the SAML provider. If you specify this parameter, you must also specify `ContextProvider`.<br>For the format, see [InstanceMetadata](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html) in the IAM Identity Center API Reference. |

Response (`CreateSAMLProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SAMLProviderArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the new SAML provider resource in IAM. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | A list of tags that are attached to the new IAM SAML provider. The returned list of tags is sorted by tag key. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateSAMLProvider`, lines 6072-6082 of the model file, verbatim): To create a SAML provider

```json
          {
            "title": "To create a SAML provider",
            "documentation": "The following example creates a SAML provider named MyUniversity from a SAML metadata document.",
            "input": {
              "Name": "MyUniversity",
              "SAMLMetadataDocument": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><md:EntityDescriptor xmlns:md=\"urn:oasis:names:tc:SAML:2.0:metadata\" entityID=\"https://idp.example.com/saml\"><md:IDPSSODescriptor WantAuthnRequestsSigned=\"false\" protocolSupportEnumeration=\"urn:oasis:names:tc:SAML:2.0:protocol\"><md:KeyDescriptor use=\"signing\"><ds:KeyInfo xmlns:ds=\"http://www.w3.org/2000/09/xmldsig#\"><ds:X509Data><ds:X509Certificate>MIIDdzCCAl+gAwIBAgIEbySuqTANBgkqhkiG9w0BAQsFADBsMRAwDgYDVQQGEwdVbmtub3duMRAwDgYDVQQIEwdVbmtub3duMRAwDgYDVQQHEwdVbmtub3duMRAwDgYDVQQKEwdVbmtub3duMRAwDgYDVQQLEwdVbmtub3duMRAwDgYDVQQDEwdFWEFNUExFMB4XDTI2MTEwMTAwMDAwMFoXDTM2MTEwMTAwMDAwMFowbDEQMA4GA1UEBhMHVW5rbm93bjEQMA4GA1UECBMHVW5rbm93bjEQMA4GA1UEBxMHVW5rbm93bjEQMA4GA1UEChMHVW5rbm93bjEQMA4GA1UECxMHVW5rbm93bjEQMA4GA1UEAxMHRVhBTVBMRTCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAEXAMPLE</ds:X509Certificate></ds:X509Data></ds:KeyInfo></md:KeyDescriptor><md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress</md:NameIDFormat><md:SingleSignOnService Binding=\"urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect\" Location=\"https://idp.example.com/saml/sso\"/></md:IDPSSODescriptor></md:EntityDescriptor>"
            },
            "output": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateSAMLProvider`, lines 6083-6104 of the model file, verbatim): To create a SAML provider with trusted identity propagation

```json
          {
            "title": "To create a SAML provider with trusted identity propagation",
            "documentation": "The following example creates a SAML provider with a context provider that uses the email attribute as the subject and maps the department attribute to a trusted context key. It also associates an IAM Identity Center instance with the provider.",
            "input": {
              "Name": "MyUniversity",
              "SAMLMetadataDocument": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><md:EntityDescriptor xmlns:md=\"urn:oasis:names:tc:SAML:2.0:metadata\" entityID=\"https://idp.example.com/saml\"><md:IDPSSODescriptor WantAuthnRequestsSigned=\"false\" protocolSupportEnumeration=\"urn:oasis:names:tc:SAML:2.0:protocol\"><md:KeyDescriptor use=\"signing\"><ds:KeyInfo xmlns:ds=\"http://www.w3.org/2000/09/xmldsig#\"><ds:X509Data><ds:X509Certificate>MIIDdzCCAl+gAwIBAgIEbySuqTANBgkqhkiG9w0BAQsFADBsMRAwDgYDVQQGEwdVbmtub3duMRAwDgYDVQQIEwdVbmtub3duMRAwDgYDVQQHEwdVbmtub3duMRAwDgYDVQQKEwdVbmtub3duMRAwDgYDVQQLEwdVbmtub3duMRAwDgYDVQQDEwdFWEFNUExFMB4XDTI2MTEwMTAwMDAwMFoXDTM2MTEwMTAwMDAwMFowbDEQMA4GA1UEBhMHVW5rbm93bjEQMA4GA1UECBMHVW5rbm93bjEQMA4GA1UEBxMHVW5rbm93bjEQMA4GA1UEChMHVW5rbm93bjEQMA4GA1UECxMHVW5rbm93bjEQMA4GA1UEAxMHRVhBTVBMRTCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAEXAMPLE</ds:X509Certificate></ds:X509Data></ds:KeyInfo></md:KeyDescriptor><md:NameIDFormat>urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress</md:NameIDFormat><md:SingleSignOnService Binding=\"urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect\" Location=\"https://idp.example.com/saml/sso\"/></md:IDPSSODescriptor></md:EntityDescriptor>",
              "ContextProvider": {
                "SubjectSourceKey": "email",
                "SubjectTypeValue": "user",
                "KeyDefinitionList": [
                  {
                    "SourceKey": "department",
                    "TargetKey": "department"
                  }
                ]
              },
              "IdentityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
            },
            "output": {
              "SAMLProviderArn": "arn:aws:iam::123456789012:saml-provider/MyUniversity"
            }
          }
```

### `CreateServiceLinkedRole`

- Creates an IAM role that is linked to a specific Amazon Web Services service. The service controls the attached policies and when the role can be deleted. This helps ensure that the service is not broken by an unexpectedly changed or deleted role, which could put your Amazon Web Services resources into an unknown state. Allowing the service to control the role helps improve service stability and proper cleanup when a service and its role are no longer needed. For more information, see [Using service-linked roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html) in the IAM User Guide.<br>To attach a policy to this service-linked role, you must make the request using the Amazon Web Services service that depends on this role.
- HTTP: `POST /` with `Action=CreateServiceLinkedRole`
- CLI: `aws iam create-service-linked-role`
- boto3: `create_service_linked_role` (client `iam`)
- IAM actions: `iam:CreateServiceLinkedRole`, `iam:PutRolePolicy`

Request (`CreateServiceLinkedRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSServiceName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The service principal for the Amazon Web Services service to which this role is attached. You use a string similar to a URL but without the http:// in front. For example: `elasticbeanstalk.amazonaws.com`.<br>Service principals are unique and case-sensitive. To find the exact service principal for your service-linked role, see [Amazon Web Services services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html) in the IAM User Guide. Look for the services that have Yes in the Service-Linked Role column. Choose the Yes link to view the service-linked role documentation for that service. |
| `Description` | string | no | length 0..1000; pattern `^[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]*$` | The description of the role. |
| `CustomSuffix` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | A string that you provide, which is combined with the service-provided prefix to form the complete role name. If you make multiple requests for the same service, then you must supply a different `CustomSuffix` for each request. Otherwise the request fails with a duplicate role name error. For example, you could add `-1` or `-debug` to the suffix.<br>Some services do not support the `CustomSuffix` parameter. If you provide an optional suffix and the operation fails, try the operation again without the suffix. |

Response (`CreateServiceLinkedRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Role` | [Role](shapes-1.md#role) |  | A [Role](https://docs.aws.amazon.com/IAM/latest/APIReference/API_Role.html) object that contains details about the newly created role. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `CreateServiceSpecificCredential`

- Generates a set of credentials consisting of a user name and password that can be used to access the service specified in the request. These credentials are generated by IAM, and can be used only for the specified service.<br>You can have a maximum of two sets of service-specific credentials for each supported service per user.<br>You can reset the password to a new service-generated value by calling [ResetServiceSpecificCredential](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ResetServiceSpecificCredential.html).<br>For more information about using service-specific credentials to authenticate to an Amazon Web Services service, refer to the following docs:<br>- For service-specific credentials with CodeCommit, refer to [IAM credentials for CodeCommit: Git credentials, SSH keys, and Amazon Web Services access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_ssh-keys.html) in the IAM User Guide.<br>- For service-specific credentials with Amazon Keyspaces (for Apache Cassandra), refer to [Use IAM with Amazon Keyspaces (for Apache Cassandra)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_keyspaces.html) in the IAM User Guide.<br>- For services that support long-term API keys, refer to [API keys for Amazon Web Services services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_api_keys_for_aws_services.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreateServiceSpecificCredential`
- CLI: `aws iam create-service-specific-credential`
- boto3: `create_service_specific_credential` (client `iam`)
- IAM actions: `iam:CreateServiceSpecificCredential`

Request (`CreateServiceSpecificCredentialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user that is to be associated with the credentials. The new service-specific credentials have the same permissions as the associated user except that they can be used only to access the specified service.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `ServiceName` | string | yes |  | The name of the Amazon Web Services service that is to be associated with the credentials. The service you specify here is the only service that can be accessed using these credentials. |
| `CredentialAgeDays` | integer | no | range 1..36600 | The number of days until the service specific credential expires. This field is only valid for services that support long-term API keys and must be a positive integer. When not specified, the credential will not expire.<br>To see which services support long-term API keys, refer to [API keys for Amazon Web Services services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_api_keys_for_aws_services.html) in the IAM User Guide. |

Response (`CreateServiceSpecificCredentialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceSpecificCredential` | [ServiceSpecificCredential](shapes-1.md#servicespecificcredential) |  | A structure that contains information about the newly created service-specific credential.<br>Important:<br>This is the only time that the password for this credential set is available. It cannot be recovered later. Instead, you must reset the password with [ResetServiceSpecificCredential](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ResetServiceSpecificCredential.html). |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceNotSupportedException`](shapes-1.md#servicenotsupportedexception)

### `CreateUser`

- Creates a new IAM user for your Amazon Web Services account.<br>For information about quotas for the number of IAM users you can create, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=CreateUser`
- CLI: `aws iam create-user`
- boto3: `create_user` (client `iam`)
- IAM actions: `iam:CreateUser`, `iam:TagUser`

Request (`CreateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path for the user name. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user to create.<br>IAM user, group, role, and policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create resources named both "MyResource" and "myresource". |
| `PermissionsBoundary` | string | no | length 20..2048 | The ARN of the managed policy that is used to set the permissions boundary for the user.<br>A permissions boundary policy defines the maximum permissions that identity-based policies can grant to an entity, but does not grant permissions. Permissions boundaries do not define the maximum permissions that a resource-based policy can grant to an entity. To learn more, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) in the IAM User Guide.<br>For more information about policy types, see [Policy types](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#access_policy-types) in the IAM User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new user. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`CreateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `User` | [User](shapes-1.md#user) |  | A structure with details about the new IAM user. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `CreateUser`, lines 6344-6359 of the model file, verbatim): To create an IAM user

```json
          {
            "title": "To create an IAM user",
            "documentation": "The following create-user command creates an IAM user named Bob in the current account.",
            "input": {
              "UserName": "Bob"
            },
            "output": {
              "User": {
                "UserName": "Bob",
                "Path": "/",
                "CreateDate": "2013-06-08T03:20:41.270Z",
                "UserId": "AKIAIOSFODNN7EXAMPLE",
                "Arn": "arn:aws:iam::123456789012:user/Bob"
              }
            }
          }
```

### `CreateVirtualMFADevice`

- Creates a new virtual MFA device for the Amazon Web Services account. After creating the virtual MFA, use [EnableMFADevice](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableMFADevice.html) to attach the MFA device to an IAM user. For more information about creating and working with virtual MFA devices, see [Using a virtual MFA device](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_VirtualMFA.html) in the IAM User Guide.<br>For information about the maximum number of MFA devices you can create, see [IAM and STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) in the IAM User Guide.<br>Important:<br>The seed information contained in the QR code and the Base32 string should be treated like any other secret access information. In other words, protect the seed information as you would your Amazon Web Services access keys or your passwords. After you provision your virtual device, you should ensure that the information is destroyed following secure procedures.
- HTTP: `POST /` with `Action=CreateVirtualMFADevice`
- CLI: `aws iam create-virtual-mfa-device`
- boto3: `create_virtual_mfa_device` (client `iam`)
- IAM actions: `iam:CreateVirtualMFADevice`, `iam:TagMFADevice`

Request (`CreateVirtualMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..512; pattern `^(\u002F)\|(\u002F[\u0021-\u007E]+\u002F)$` | The path for the virtual MFA device. For more information about paths, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_Identifiers.html) in the IAM User Guide.<br>This parameter is optional. If it is not included, it defaults to a slash (/).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of either a forward slash (/) by itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (`\u0021`) through the DEL character (`\u007F`), including most punctuation characters, digits, and upper and lowercased letters. |
| `VirtualMFADeviceName` | string | yes | length 1..; pattern `^[\w+=,.@-]+$` | The name of the virtual MFA device, which must be unique. Use with path to uniquely identify a virtual MFA device.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tags that you want to attach to the new IAM virtual MFA device. Each tag consists of a key name and an associated value. For more information about tagging, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the IAM User Guide.<br>Note:<br>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created. |

Response (`CreateVirtualMFADeviceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualMFADevice` | [VirtualMFADevice](shapes-1.md#virtualmfadevice) |  | A structure containing details about the new virtual MFA device. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeactivateMFADevice`

- Deactivates the specified MFA device and removes it from association with the user name for which it was originally enabled.<br>For more information about creating and working with virtual MFA devices, see [Enabling a virtual multi-factor authentication (MFA) device](https://docs.aws.amazon.com/IAM/latest/UserGuide/Using_VirtualMFA.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeactivateMFADevice`
- CLI: `aws iam deactivate-mfa-device`
- boto3: `deactivate_mfa_device` (client `iam`)
- IAM actions: `iam:DeactivateMFADevice`

Request (`DeactivateMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user whose MFA device you want to deactivate.<br>This parameter is optional. If no user name is included, it defaults to the principal making the request. When you make this request with root user credentials, you must use an [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) session to omit the user name.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the device ARN.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: =,.@:/- |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityTemporarilyUnmodifiableException`](shapes-1.md#entitytemporarilyunmodifiableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteAccessKey`

- Deletes the access key pair associated with the specified IAM user.<br>If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated users.
- HTTP: `POST /` with `Action=DeleteAccessKey`
- CLI: `aws iam delete-access-key`
- boto3: `delete_access_key` (client `iam`)
- IAM actions: `iam:DeleteAccessKey`

Request (`DeleteAccessKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user whose access key pair you want to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `AccessKeyId` | string | yes | length 16..128; pattern `^[\w]+$` | The access key ID for the access key ID and secret access key you want to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteAccessKey`, lines 7142-7149 of the model file, verbatim): To delete an access key for an IAM user

```json
          {
            "title": "To delete an access key for an IAM user",
            "documentation": "The following command deletes one access key (access key ID and secret access key) assigned to the IAM user named Bob.",
            "input": {
              "UserName": "Bob",
              "AccessKeyId": "AKIDPMS9RO4H3FEXAMPLE"
            }
          }
```

### `DeleteAccountAlias`

- Deletes the specified Amazon Web Services account alias. For information about using an Amazon Web Services account alias, see [Creating, deleting, and listing an Amazon Web Services account alias](https://docs.aws.amazon.com/signin/latest/userguide/CreateAccountAlias.html) in the Amazon Web Services Sign-In User Guide.
- HTTP: `POST /` with `Action=DeleteAccountAlias`
- CLI: `aws iam delete-account-alias`
- boto3: `delete_account_alias` (client `iam`)
- IAM actions: `iam:DeleteAccountAlias`

Request (`DeleteAccountAliasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountAlias` | string | yes | length 3..63; pattern `^[a-z0-9]([a-z0-9]\|-(?!-)){1,61}[a-z0-9]$` | The name of the account alias to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of lowercase letters, digits, and dashes. You cannot start or finish with a dash, nor can you have two dashes in a row. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteAccountAlias`, lines 7199-7205 of the model file, verbatim): To delete an account alias

```json
          {
            "title": "To delete an account alias",
            "documentation": "The following command removes the alias mycompany from the current AWS account:",
            "input": {
              "AccountAlias": "mycompany"
            }
          }
```

### `DeleteAccountPasswordPolicy`

- Deletes the password policy for the Amazon Web Services account. There are no parameters.
- HTTP: `POST /` with `Action=DeleteAccountPasswordPolicy`
- CLI: `aws iam delete-account-password-policy`
- boto3: `delete_account_password_policy` (client `iam`)
- IAM actions: `iam:DeleteAccountPasswordPolicy`

Request: none

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteAccountPasswordPolicy`, lines 7246-7249 of the model file, verbatim): To delete the current account password policy

```json
          {
            "title": "To delete the current account password policy",
            "documentation": "The following command removes the password policy from the current AWS account:"
          }
```

### `DeleteGroup`

- Deletes the specified IAM group. The group must not contain any users or have any attached policies.
- HTTP: `POST /` with `Action=DeleteGroup`
- CLI: `aws iam delete-group`
- boto3: `delete_group` (client `iam`)
- IAM actions: `iam:DeleteGroup`

Request (`DeleteGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the IAM group to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteGroupPolicy`

- Deletes the specified inline policy that is embedded in the specified IAM group.<br>A group can also have managed policies attached to it. To detach a managed policy from a group, use [DetachGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachGroupPolicy.html). For more information about policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeleteGroupPolicy`
- CLI: `aws iam delete-group-policy`
- boto3: `delete_group_policy` (client `iam`)
- IAM actions: `iam:DeleteGroupPolicy`

Request (`DeleteGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) identifying the group that the policy is embedded in.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name identifying the policy document to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteGroupPolicy`, lines 7318-7325 of the model file, verbatim): To delete a policy from an IAM group

```json
          {
            "title": "To delete a policy from an IAM group",
            "documentation": "The following command deletes the policy named ExamplePolicy from the group named Admins:",
            "input": {
              "GroupName": "Admins",
              "PolicyName": "ExamplePolicy"
            }
          }
```

### `DeleteInstanceProfile`

- Deletes the specified instance profile. The instance profile must not have an associated role.<br>Important:<br>Make sure that you do not have any Amazon EC2 instances running with the instance profile you are about to delete. Deleting a role or instance profile that is associated with a running instance will break any applications running on the instance.<br>For more information about instance profiles, see [Using instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeleteInstanceProfile`
- CLI: `aws iam delete-instance-profile`
- boto3: `delete_instance_profile` (client `iam`)
- IAM actions: `iam:DeleteInstanceProfile`

Request (`DeleteInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceProfileName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the instance profile to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteInstanceProfile`, lines 7391-7397 of the model file, verbatim): To delete an instance profile

```json
          {
            "title": "To delete an instance profile",
            "documentation": "The following command deletes the instance profile named ExampleInstanceProfile",
            "input": {
              "InstanceProfileName": "ExampleInstanceProfile"
            }
          }
```

### `DeleteLoginProfile`

- Deletes the password for the specified IAM user or root user, For more information, see [Managing passwords for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_admin-change-user.html).<br>You can use the CLI, the Amazon Web Services API, or the Users page in the IAM console to delete a password for any IAM user. You can use [ChangePassword](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ChangePassword.html) to update, but not delete, your own password in the My Security Credentials page in the Amazon Web Services Management Console.<br>Important:<br>Deleting a user's password does not prevent a user from accessing Amazon Web Services through the command line interface or the API. To prevent all user access, you must also either make any access keys inactive or delete them. For more information about making keys inactive or deleting them, see [UpdateAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateAccessKey.html) and [DeleteAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteAccessKey.html).
- HTTP: `POST /` with `Action=DeleteLoginProfile`
- CLI: `aws iam delete-login-profile`
- boto3: `delete_login_profile` (client `iam`)
- IAM actions: `iam:DeleteLoginProfile`

Request (`DeleteLoginProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the user whose password you want to delete.<br>This parameter is optional. If no user name is included, it defaults to the principal making the request. When you make this request with root user credentials, you must use an [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) session to omit the user name.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`EntityTemporarilyUnmodifiableException`](shapes-1.md#entitytemporarilyunmodifiableexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteLoginProfile`, lines 7441-7447 of the model file, verbatim): To delete a password for an IAM user

```json
          {
            "title": "To delete a password for an IAM user",
            "documentation": "The following command deletes the password for the IAM user named Bob.",
            "input": {
              "UserName": "Bob"
            }
          }
```

### `DeleteOpenIDConnectProvider`

- Deletes an OpenID Connect identity provider (IdP) resource object in IAM. Deleting the provider also deletes its trusted identity propagation context provider and removes any IAM Identity Center instance association.<br>Deleting an IAM OIDC provider resource does not update any roles that reference the provider as a principal in their trust policies. Any attempt to assume a role that references a deleted provider fails.
- HTTP: `POST /` with `Action=DeleteOpenIDConnectProvider`
- CLI: `aws iam delete-open-id-connect-provider`
- boto3: `delete_open_id_connect_provider` (client `iam`)
- IAM actions: `iam:DeleteOpenIDConnectProvider`

Request (`DeleteOpenIDConnectProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenIDConnectProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM OpenID Connect provider resource object to delete. You can get a list of OpenID Connect provider resource ARNs by using the [ListOpenIDConnectProviders](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html) operation. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeletePolicy`

- Deletes the specified managed policy.<br>Before you can delete a managed policy, you must first detach the policy from all users, groups, and roles that it is attached to. In addition, you must delete all the policy's versions. The following steps describe the process for deleting a managed policy:<br>- Detach the policy from all users, groups, and roles that the policy is attached to, using [DetachUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachUserPolicy.html), [DetachGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachGroupPolicy.html), or [DetachRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachRolePolicy.html). To list all the users, groups, and roles that a policy is attached to, use [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html).<br>- Delete all versions of the policy using [DeletePolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeletePolicyVersion.html). To list the policy's versions, use [ListPolicyVersions](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicyVersions.html). You cannot use [DeletePolicyVersion](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeletePolicyVersion.html) to delete the version that is marked as the default version. You delete the policy's default version in the next step of the process.<br>- Delete the policy (this automatically deletes the policy's default version) using this operation.<br>For information about managed policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeletePolicy`
- CLI: `aws iam delete-policy`
- boto3: `delete_policy` (client `iam`)
- IAM actions: `iam:DeletePolicy`

Request (`DeletePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy you want to delete.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response: none

Errors: [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeletePolicyVersion`

- Deletes the specified version from the specified managed policy.<br>You cannot delete the default version from a policy using this operation. To delete the default version from a policy, use [DeletePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeletePolicy.html). To find out which version of a policy is marked as the default version, use [ListPolicyVersions](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicyVersions.html).<br>For information about versions for managed policies, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeletePolicyVersion`
- CLI: `aws iam delete-policy-version`
- boto3: `delete_policy_version` (client `iam`)
- IAM actions: `iam:DeletePolicyVersion`

Request (`DeletePolicyVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM policy from which you want to delete a version.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `VersionId` | string | yes | pattern `^v[1-9][0-9]*(\.[A-Za-z0-9-]*)?$` | The policy version to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that consists of the lowercase letter 'v' followed by one or two digits, and optionally followed by a period '.' and a string of letters and digits.<br>For more information about managed policy versions, see [Versioning for managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-versions.html) in the IAM User Guide. |

Response: none

Errors: [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteRole`

- Deletes the specified role. Unlike the Amazon Web Services Management Console, when you delete a role programmatically, you must delete the items attached to the role manually, or the deletion fails. For more information, see [Deleting an IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage_delete.html#roles-managingrole-deleting-cli). Before attempting to delete a role, remove the following attached items:<br>- Inline policies ([DeleteRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteRolePolicy.html))<br>- Attached managed policies ([DetachRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachRolePolicy.html))<br>- Instance profile ([RemoveRoleFromInstanceProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_RemoveRoleFromInstanceProfile.html))<br>- Optional – Delete instance profile after detaching from role for resource clean up ([DeleteInstanceProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteInstanceProfile.html))<br>Important:<br>Make sure that you do not have any Amazon EC2 instances running with the role you are about to delete. Deleting a role or instance profile that is associated with a running instance will break any applications running on the instance.
- HTTP: `POST /` with `Action=DeleteRole`
- CLI: `aws iam delete-role`
- boto3: `delete_role` (client `iam`)
- IAM actions: `iam:DeleteRole`

Request (`DeleteRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the role to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `DeleteRole`, lines 7632-7638 of the model file, verbatim): To delete an IAM role

```json
          {
            "title": "To delete an IAM role",
            "documentation": "The following command removes the role named Test-Role.",
            "input": {
              "RoleName": "Test-Role"
            }
          }
```

### `DeleteRolePermissionsBoundary`

- Deletes the permissions boundary for the specified IAM role.<br>You cannot set the boundary for a service-linked role.<br>Important:<br>Deleting the permissions boundary for a role might increase its permissions. For example, it might allow anyone who assumes the role to perform all the actions granted in its permissions policies.
- HTTP: `POST /` with `Action=DeleteRolePermissionsBoundary`
- CLI: `aws iam delete-role-permissions-boundary`
- boto3: `delete_role_permissions_boundary` (client `iam`)
- IAM actions: `iam:DeleteRolePermissionsBoundary`

Request (`DeleteRolePermissionsBoundaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM role from which you want to remove the permissions boundary. |

Response: none

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

### `DeleteRolePolicy`

- Deletes the specified inline policy that is embedded in the specified IAM role.<br>A role can also have managed policies attached to it. To detach a managed policy from a role, use [DetachRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachRolePolicy.html). For more information about policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeleteRolePolicy`
- CLI: `aws iam delete-role-policy`
- boto3: `delete_role_policy` (client `iam`)
- IAM actions: `iam:DeleteRolePolicy`

Request (`DeleteRolePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) identifying the role that the policy is embedded in.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the inline policy to delete from the specified IAM role.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`UnmodifiableEntityException`](shapes-1.md#unmodifiableentityexception)

Example from the model (`smithy.api#examples` of `DeleteRolePolicy`, lines 7705-7712 of the model file, verbatim): To remove a policy from an IAM role

```json
          {
            "title": "To remove a policy from an IAM role",
            "documentation": "The following command removes the policy named ExamplePolicy from the role named Test-Role.",
            "input": {
              "RoleName": "Test-Role",
              "PolicyName": "ExamplePolicy"
            }
          }
```

### `DeleteSAMLProvider`

- Deletes a SAML provider resource in IAM.<br>Deleting the provider resource from IAM does not update any roles that reference the SAML provider resource's ARN as a principal in their trust policies. Any attempt to assume a role that references a non-existent provider resource ARN fails.<br>Note:<br>This operation requires [Signature Version 4](https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html).
- HTTP: `POST /` with `Action=DeleteSAMLProvider`
- CLI: `aws iam delete-saml-provider`
- boto3: `delete_saml_provider` (client `iam`)
- IAM actions: `iam:DeleteSAMLProvider`

Request (`DeleteSAMLProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SAMLProviderArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the SAML provider to delete. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteSSHPublicKey`

- Deletes the specified SSH public key.<br>The SSH public key deleted by this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an CodeCommit repository, see [Set up CodeCommit for SSH connections](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-credentials-ssh.html) in the CodeCommit User Guide.
- HTTP: `POST /` with `Action=DeleteSSHPublicKey`
- CLI: `aws iam delete-ssh-public-key`
- boto3: `delete_ssh_public_key` (client `iam`)
- IAM actions: `iam:DeleteSSHPublicKey`

Request (`DeleteSSHPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the SSH public key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `SSHPublicKeyId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier for the SSH public key.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |

Response: none

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `DeleteServerCertificate`

- Deletes the specified server certificate.<br>For more information about working with server certificates, see [Working with server certificates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the IAM User Guide. This topic also includes a list of Amazon Web Services services that can use the server certificates that you manage with IAM.<br>Important:<br>If you are using a server certificate with Elastic Load Balancing, deleting the certificate could have implications for your application. If Elastic Load Balancing doesn't detect the deletion of bound certificates, it may continue to use the certificates. This could cause Elastic Load Balancing to stop accepting traffic. We recommend that you remove the reference to the certificate from Elastic Load Balancing before using this command to delete the certificate. For more information, see [DeleteLoadBalancerListeners](https://docs.aws.amazon.com/ElasticLoadBalancing/latest/APIReference/API_DeleteLoadBalancerListeners.html) in the Elastic Load Balancing API Reference.
- HTTP: `POST /` with `Action=DeleteServerCertificate`
- CLI: `aws iam delete-server-certificate`
- boto3: `delete_server_certificate` (client `iam`)
- IAM actions: `iam:DeleteServerCertificate`

Request (`DeleteServerCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the server certificate you want to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteServiceLinkedRole`

- Submits a service-linked role deletion request and returns a `DeletionTaskId`, which you can use to check the status of the deletion. Before you call this operation, confirm that the role has no active sessions and that any resources used by the role in the linked service are deleted. If you call this operation more than once for the same service-linked role and an earlier deletion task is not complete, then the `DeletionTaskId` of the earlier request is returned.<br>If you submit a deletion request for a service-linked role whose linked service is still accessing a resource, then the deletion task fails. If it fails, the [GetServiceLinkedRoleDeletionStatus](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetServiceLinkedRoleDeletionStatus.html) operation returns the reason for the failure, usually including the resources that must be deleted. To delete the service-linked role, you must first remove those resources from the linked service and then submit the deletion request again. Resources are specific to the service that is linked to the role. For more information about removing resources from a service, see the [Amazon Web Services documentation](http://docs.aws.amazon.com/) for your service.<br>For more information about service-linked roles, see [Roles terms and concepts: Amazon Web Services service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#iam-term-service-linked-role) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeleteServiceLinkedRole`
- CLI: `aws iam delete-service-linked-role`
- boto3: `delete_service_linked_role` (client `iam`)
- IAM actions: `iam:DeleteServiceLinkedRole`

Request (`DeleteServiceLinkedRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the service-linked role to be deleted. |

Response (`DeleteServiceLinkedRoleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletionTaskId` | string | length 1..1000 | The deletion task identifier that you can use to check the status of the deletion. This identifier is returned in the format `task/aws-service-role/<service-principal-name>/<role-name>/<task-uuid>`. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteServiceSpecificCredential`

- Deletes the specified service-specific credential.
- HTTP: `POST /` with `Action=DeleteServiceSpecificCredential`
- CLI: `aws iam delete-service-specific-credential`
- boto3: `delete_service_specific_credential` (client `iam`)
- IAM actions: `iam:DeleteServiceSpecificCredential`

Request (`DeleteServiceSpecificCredentialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..64; pattern `^[\w+=,.@-]+$` | The name of the IAM user associated with the service-specific credential. If this value is not specified, then the operation assumes the user whose credentials are used to call the operation.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `ServiceSpecificCredentialId` | string | yes | length 20..128; pattern `^[\w]+$` | The unique identifier of the service-specific credential. You can get this value by calling [ListServiceSpecificCredentials](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListServiceSpecificCredentials.html).<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters that can consist of any upper or lowercased letter or digit. |

Response: none

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception)

### `DeleteSigningCertificate`

- Deletes a signing certificate associated with the specified IAM user.<br>If you do not specify a user name, IAM determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no associated IAM users.
- HTTP: `POST /` with `Action=DeleteSigningCertificate`
- CLI: `aws iam delete-signing-certificate`
- boto3: `delete_signing_certificate` (client `iam`)
- IAM actions: `iam:DeleteSigningCertificate`

Request (`DeleteSigningCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user the signing certificate belongs to.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `CertificateId` | string | yes | length 24..128; pattern `^[\w]+$` | The ID of the signing certificate to delete.<br>The format of this parameter, as described by its [regex](http://wikipedia.org/wiki/regex) pattern, is a string of characters that can be upper- or lower-cased letters or digits. |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteSigningCertificate`, lines 7993-8000 of the model file, verbatim): To delete a signing certificate for an IAM user

```json
          {
            "title": "To delete a signing certificate for an IAM user",
            "documentation": "The following command deletes the specified signing certificate for the IAM user named Anika.",
            "input": {
              "UserName": "Anika",
              "CertificateId": "TA7SMP42TDN5Z26OBPJE7EXAMPLE"
            }
          }
```

### `DeleteUser`

- Deletes the specified IAM user. Unlike the Amazon Web Services Management Console, when you delete a user programmatically, you must delete the items attached to the user manually, or the deletion fails. For more information, see [Deleting an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_manage.html#id_users_deleting_cli). Before attempting to delete a user, remove the following items:<br>- Password ([DeleteLoginProfile](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteLoginProfile.html))<br>- Access keys ([DeleteAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteAccessKey.html))<br>- Signing certificate ([DeleteSigningCertificate](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteSigningCertificate.html))<br>- SSH public key ([DeleteSSHPublicKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteSSHPublicKey.html))<br>- Git credentials ([DeleteServiceSpecificCredential](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteServiceSpecificCredential.html))<br>- Multi-factor authentication (MFA) device ([DeactivateMFADevice](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeactivateMFADevice.html), [DeleteVirtualMFADevice](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteVirtualMFADevice.html))<br>- Inline policies ([DeleteUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteUserPolicy.html))<br>- Attached managed policies ([DetachUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachUserPolicy.html))<br>- Group memberships ([RemoveUserFromGroup](https://docs.aws.amazon.com/IAM/latest/APIReference/API_RemoveUserFromGroup.html))
- HTTP: `POST /` with `Action=DeleteUser`
- CLI: `aws iam delete-user`
- boto3: `delete_user` (client `iam`)
- IAM actions: `iam:DeleteUser`

Request (`DeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name of the user to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteUser`, lines 8053-8059 of the model file, verbatim): To delete an IAM user

```json
          {
            "title": "To delete an IAM user",
            "documentation": "The following command removes the IAM user named Bob from the current account.",
            "input": {
              "UserName": "Bob"
            }
          }
```

### `DeleteUserPermissionsBoundary`

- Deletes the permissions boundary for the specified IAM user.<br>Important:<br>Deleting the permissions boundary for a user might increase its permissions by allowing the user to perform all the actions granted in its permissions policies.
- HTTP: `POST /` with `Action=DeleteUserPermissionsBoundary`
- CLI: `aws iam delete-user-permissions-boundary`
- boto3: `delete_user_permissions_boundary` (client `iam`)
- IAM actions: `iam:DeleteUserPermissionsBoundary`

Request (`DeleteUserPermissionsBoundaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..64; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) of the IAM user from which you want to remove the permissions boundary. |

Response: none

Errors: [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `DeleteUserPolicy`

- Deletes the specified inline policy that is embedded in the specified IAM user.<br>A user can also have managed policies attached to it. To detach a managed policy from a user, use [DetachUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachUserPolicy.html). For more information about policies, refer to [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/policies-managed-vs-inline.html) in the IAM User Guide.
- HTTP: `POST /` with `Action=DeleteUserPolicy`
- CLI: `aws iam delete-user-policy`
- boto3: `delete_user_policy` (client `iam`)
- IAM actions: `iam:DeleteUserPolicy`

Request (`DeleteUserPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name (friendly name, not ARN) identifying the user that the policy is embedded in.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |
| `PolicyName` | string | yes | length 1..128; pattern `^[\w+=,.@-]+$` | The name identifying the policy document to delete.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@- |

Response: none

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteUserPolicy`, lines 8120-8127 of the model file, verbatim): To remove a policy from an IAM user

```json
          {
            "title": "To remove a policy from an IAM user",
            "documentation": "The following delete-user-policy command removes the specified policy from the IAM user named Juan:",
            "input": {
              "UserName": "Juan",
              "PolicyName": "ExamplePolicy"
            }
          }
```

### `DeleteVirtualMFADevice`

- Deletes a virtual MFA device.<br>Note:<br>You must deactivate a user's virtual MFA device before you can delete it. For information about deactivating MFA devices, see [DeactivateMFADevice](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeactivateMFADevice.html).
- HTTP: `POST /` with `Action=DeleteVirtualMFADevice`
- CLI: `aws iam delete-virtual-mfa-device`
- boto3: `delete_virtual_mfa_device` (client `iam`)
- IAM actions: `iam:DeleteVirtualMFADevice`

Request (`DeleteVirtualMFADeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SerialNumber` | string | yes | length 9..256; pattern `^[\w+=/:,.@-]+$` | The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the same as the ARN.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex)) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: =,.@:/- |

Response: none

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DeleteConflictException`](shapes-1.md#deleteconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteVirtualMFADevice`, lines 8196-8202 of the model file, verbatim): To remove a virtual MFA device

```json
          {
            "title": "To remove a virtual MFA device",
            "documentation": "The following delete-virtual-mfa-device command removes the specified MFA device from the current AWS account.",
            "input": {
              "SerialNumber": "arn:aws:iam::123456789012:mfa/ExampleName"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/iam/2010-05-08/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
