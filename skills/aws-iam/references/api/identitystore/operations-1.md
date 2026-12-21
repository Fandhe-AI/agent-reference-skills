---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/identitystore/service/2020-06-15/identitystore-2020-06-15.json
---

# AWS SSO Identity Store operations (identitystore)

## Signature / Usage

Operations of `identitystore` (sdkId `identitystore`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateGroup`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSIdentityStore.CreateGroup
```

## Options / Props

### `CreateGroup`

- Creates a group within the specified identity store.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.CreateGroup`
- CLI: `aws identitystore create-group`
- boto3: `create_group` (client `identitystore`)
- IAM actions: `identitystore:CreateGroup`, `sso-directory:CreateGroup`

Request (`CreateGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `DisplayName` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the name of the group. This value is commonly displayed when the group is referenced. `Administrator` and `AWSAdministrators` are reserved names and can't be used for users or groups. |
| `Description` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the description of the group. |

Response (`CreateGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `GroupId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the newly created group in the identity store. |
| `GroupArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the newly created group in the identity store. For example, `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `Revision` | string | length 1..64; pattern `^[0-9]+$` | The revision of the newly created group in the identity store. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGroupMembership`

- Creates a relationship between a member and a group. The following identifiers must be specified: `GroupId`, `IdentityStoreId`, and `MemberId`.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.CreateGroupMembership`
- CLI: `aws identitystore create-group-membership`
- boto3: `create_group_membership` (client `identitystore`)
- IAM actions: `identitystore:CreateGroupMembership`, `sso-directory:AddMemberToGroup`

Request (`CreateGroupMembershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `GroupId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store.<br>You can specify the group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `MemberId` | [MemberId](shapes-1.md#memberid) | yes |  | An object that contains the identifier of a group member. Setting the `UserID` field to the specific identifier for a user indicates that the user is a member of the group. |

Response (`CreateGroupMembershipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `MembershipId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a newly created `GroupMembership` in an identity store. |
| `MembershipArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the newly created group membership in the identity store. For example, `arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateUser`

- Creates a user within the specified identity store.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.CreateUser`
- CLI: `aws identitystore create-user`
- boto3: `create_user` (client `identitystore`)
- IAM actions: `identitystore:CreateUser`, `sso-directory:CreateUser`

Request (`CreateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `UserName` | string | no | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | A unique string used to identify the user. The length limit is 128 characters. This value can consist of letters, accented characters, symbols, numbers, and punctuation. This value is specified at the time the user is created and stored as an attribute of the user object in the identity store. `Administrator` and `AWSAdministrators` are reserved names and can't be used for users or groups. |
| `Name` | [Name](shapes-1.md#name) | no |  | An object containing the name of the user. When used in IAM Identity Center, this parameter is required. |
| `DisplayName` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the name of the user. This value is typically formatted for display when the user is referenced. For example, "John Doe." When used in IAM Identity Center, this parameter is required. |
| `NickName` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing an alternate name for the user. |
| `ProfileUrl` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing a URL that might be associated with the user. |
| `Emails` | list<[Email](shapes-1.md#email)> | no | length 1..1 | A list of `Email` objects containing email addresses associated with the user. |
| `Addresses` | list<[Address](shapes-1.md#address)> | no | length 1..1 | A list of `Address` objects containing addresses associated with the user. |
| `PhoneNumbers` | list<[PhoneNumber](shapes-1.md#phonenumber)> | no | length 1..1 | A list of `PhoneNumber` objects containing phone numbers associated with the user. |
| `UserType` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string indicating the type of user. Possible values are left unspecified. The value can vary based on your specific use case. |
| `Title` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the title of the user. Possible values are left unspecified. The value can vary based on your specific use case. |
| `PreferredLanguage` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the preferred language of the user. For example, "American English" or "en-us." |
| `Locale` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the geographical region or location of the user. |
| `Timezone` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the time zone of the user. |
| `Photos` | list<[Photo](shapes-1.md#photo)> | no | length 1..3 | A list of photos associated with the user. You can add up to 3 photos per user. Each photo can include a value, type, display name, and primary designation. |
| `Website` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The user's personal website or blog URL. This field allows users to provide a link to their personal or professional website. |
| `Birthdate` | string | no | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The user's birthdate in YYYY-MM-DD format. This field supports standard date format for storing personal information. |
| `Roles` | list<[Role](shapes-1.md#role)> | no | length 1..1 | A list of `Role` objects containing roles associated with the user. |
| `Extensions` | map<string, document> | no | length 1..10 | A map with additional attribute extensions for the user. Each map key corresponds to an extension name, while map values represent extension data in `Document` type (not supported by Java V1, Go V1 and older versions of the CLI). `aws:identitystore:enterprise` is the only supported extension name. |

Response (`CreateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `UserId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the newly created user in the identity store. |
| `UserArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the newly created user in the identity store. For example, `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Revision` | string | length 1..64; pattern `^[0-9]+$` | The revision of the newly created user in the identity store. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGroup`

- Delete a group within an identity store given `GroupId`.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DeleteGroup`
- CLI: `aws identitystore delete-group`
- boto3: `delete_group` (client `identitystore`)
- IAM actions: `identitystore:DeleteGroup`, `sso-directory:DeleteGroup`
- Idempotent

Request (`DeleteGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `GroupId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store.<br>You can specify the group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `Revision` | string | no | length 1..64; pattern `^[0-9]+$` | The expected current revision of the group. When you provide this value, the group is deleted only if it matches the current revision of the group in the identity store. If the value doesn't match, the operation fails with a `ConflictException`. If you don't provide this value, the group is deleted regardless of its current revision. |

Response (`DeleteGroupResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGroupMembership`

- Delete a membership within a group given `MembershipId`.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DeleteGroupMembership`
- CLI: `aws identitystore delete-group-membership`
- boto3: `delete_group_membership` (client `identitystore`)
- IAM actions: `identitystore:DeleteGroupMembership`, `sso-directory:RemoveMemberFromGroup`
- Idempotent

Request (`DeleteGroupMembershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `MembershipId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a `GroupMembership` in an identity store.<br>You can specify the group membership by ID or by Amazon Resource Name (ARN). For example, membership ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE33333` or membership ARN `arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333`. |

Response (`DeleteGroupMembershipResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteUser`

- Deletes a user within an identity store given `UserId`.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DeleteUser`
- CLI: `aws identitystore delete-user`
- boto3: `delete_user` (client `identitystore`)
- IAM actions: `identitystore:DeleteUser`, `sso-directory:DeleteUser`
- Idempotent

Request (`DeleteUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `UserId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a user in the identity store.<br>You can specify the user by ID or by Amazon Resource Name (ARN). For example, user ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111` or user ARN `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Revision` | string | no | length 1..64; pattern `^[0-9]+$` | The expected current revision of the user. When you provide this value, the user is deleted only if it matches the current revision of the user in the identity store. If the value doesn't match, the operation fails with a `ConflictException`. If you don't provide this value, the user is deleted regardless of its current revision. |

Response (`DeleteUserResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeGroup`

- Retrieves the group metadata and attributes from `GroupId` in an identity store.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DescribeGroup`
- CLI: `aws identitystore describe-group`
- boto3: `describe_group` (client `identitystore`)
- IAM actions: `identitystore:DescribeGroup`, `sso-directory:DescribeGroup`, `sso-directory:DescribeGroups`
- Read-only

Request (`DescribeGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store, such as `d-1234567890`. In this example, `d-` is a fixed prefix, and `1234567890` is a randomly generated string that contains numbers and lower case letters. This value is generated at the time that a new identity store is created.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `GroupId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store.<br>You can specify the group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |

Response (`DescribeGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `GroupId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store. |
| `GroupArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the group in the identity store. For example, `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `Revision` | string | length 1..64; pattern `^[0-9]+$` | The current revision of the group in the identity store. This value changes each time the group is modified. |
| `DisplayName` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The group’s display name value. The length limit is 1,024 characters. This value can consist of letters, accented characters, symbols, numbers, punctuation, tab, new line, carriage return, space, and nonbreaking space in this attribute. This value is specified at the time that the group is created and stored as an attribute of the group object in the identity store. |
| `ExternalIds` | list<[ExternalId](shapes-1.md#externalid)> | length 1..10 | A list of `ExternalId` objects that contains the identifiers issued to this resource by an external identity provider. |
| `Description` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing a description of the group. |
| `CreatedAt` | timestamp |  | The date and time the group was created. |
| `UpdatedAt` | timestamp |  | The date and time the group was last updated. |
| `CreatedBy` | string |  | The identifier of the user or system that created the group. |
| `UpdatedBy` | string |  | The identifier of the user or system that last updated the group. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeGroupMembership`

- Retrieves membership metadata and attributes from `MembershipId` in an identity store.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DescribeGroupMembership`
- CLI: `aws identitystore describe-group-membership`
- boto3: `describe_group_membership` (client `identitystore`)
- IAM actions: `identitystore:DescribeGroupMembership`, `sso-directory:ListGroupsForMember`, `sso-directory:ListGroupsForUser`
- Read-only

Request (`DescribeGroupMembershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `MembershipId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a `GroupMembership` in an identity store.<br>You can specify the group membership by ID or by Amazon Resource Name (ARN). For example, membership ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE33333` or membership ARN `arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333`. |

Response (`DescribeGroupMembershipResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `MembershipId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a `GroupMembership` in an identity store. |
| `MembershipArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the group membership in the identity store. For example, `arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333`. |
| `GroupId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store. |
| `MemberId` | [MemberId](shapes-1.md#memberid) |  |  |
| `CreatedAt` | timestamp |  | The date and time the group membership was created. |
| `UpdatedAt` | timestamp |  | The date and time the group membership was last updated. |
| `CreatedBy` | string |  | The identifier of the user or system that created the group membership. |
| `UpdatedBy` | string |  | The identifier of the user or system that last updated the group membership. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeIdentityStore`

- Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DescribeIdentityStore`
- CLI: `aws identitystore describe-identity-store`
- boto3: `describe_identity_store` (client `identitystore`)
- IAM actions: `identitystore:DescribeIdentityStore`
- Read-only

Request (`DescribeIdentityStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |

Response (`DescribeIdentityStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `IdentityStoreArn` | string | length 62..93; pattern `^arn:aws[a-z-]*:identitystore::\d{12}:identitystore/(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of the identity store. For example, `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `NetworkConfiguration` | [NetworkConfigurationDetails](shapes-1.md#networkconfigurationdetails) |  | The network configuration of the identity store. This configuration controls whether access through a virtual private cloud (VPC) endpoint is required, and which source VPCs and IP addresses are allowed. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeUser`

- Retrieves the user metadata and attributes from the `UserId` in an identity store.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.DescribeUser`
- CLI: `aws identitystore describe-user`
- boto3: `describe_user` (client `identitystore`)
- IAM actions: `identitystore:DescribeUser`, `sso-directory:DescribeUser`, `sso-directory:DescribeUsers`
- Read-only

Request (`DescribeUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store, such as `d-1234567890`. In this example, `d-` is a fixed prefix, and `1234567890` is a randomly generated string that contains numbers and lower case letters. This value is generated at the time that a new identity store is created.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `UserId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a user in the identity store.<br>You can specify the user by ID or by Amazon Resource Name (ARN). For example, user ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111` or user ARN `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Extensions` | list<string> | no | length 1..10 | A collection of extension names indicating what extensions the service should retrieve alongside other user attributes. `aws:identitystore:enterprise` is the only supported extension name. |

Response (`DescribeUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `UserId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a user in the identity store. |
| `UserArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the user in the identity store. For example, `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Revision` | string | length 1..64; pattern `^[0-9]+$` | The current revision of the user in the identity store. This value changes each time the user is modified. |
| `UserName` | string | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$`; sensitive | A unique string used to identify the user. The length limit is 128 characters. This value can consist of letters, accented characters, symbols, numbers, and punctuation. This value is specified at the time the user is created and stored as an attribute of the user object in the identity store. |
| `ExternalIds` | list<[ExternalId](shapes-1.md#externalid)> | length 1..10 | A list of `ExternalId` objects that contains the identifiers issued to this resource by an external identity provider. |
| `Name` | [Name](shapes-1.md#name) |  | The name of the user. |
| `DisplayName` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The display name of the user. |
| `NickName` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | An alternative descriptive name for the user. |
| `ProfileUrl` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A URL link for the user's profile. |
| `Emails` | list<[Email](shapes-1.md#email)> | length 1..1 | The email address of the user. |
| `Addresses` | list<[Address](shapes-1.md#address)> | length 1..1 | The physical address of the user. |
| `PhoneNumbers` | list<[PhoneNumber](shapes-1.md#phonenumber)> | length 1..1 | A list of `PhoneNumber` objects associated with a user. |
| `UserType` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string indicating the type of user. |
| `Title` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the title of the user. |
| `PreferredLanguage` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The preferred language of the user. |
| `Locale` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | A string containing the geographical region or location of the user. |
| `Timezone` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The time zone for a user. |
| `UserStatus` | [UserStatus](shapes-1.md#userstatus) |  | The current status of the user account. |
| `Photos` | list<[Photo](shapes-1.md#photo)> | length 1..3 | A list of photos associated with the user. Returns up to 3 photos with their associated metadata including type, display name, and primary designation. |
| `Website` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The user's personal website or blog URL. Returns the stored website information for the user. |
| `Birthdate` | string | length 1..1024; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}\t\n\r  　]+$`; sensitive | The user's birthdate in YYYY-MM-DD format. This field returns the stored birthdate information for the user. |
| `Roles` | list<[Role](shapes-1.md#role)> | length 1..1 | The roles of the user. |
| `CreatedAt` | timestamp |  | The date and time the user was created. |
| `CreatedBy` | string |  | The identifier of the user or system that created the user. |
| `UpdatedAt` | timestamp |  | The date and time the user was last updated. |
| `UpdatedBy` | string |  | The identifier of the user or system that last updated the user. |
| `Extensions` | map<string, document> | length 1..10 | A map of explicitly requested attribute extensions associated with the user. Not populated if the user has no requested extensions. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGroupId`

- Retrieves `GroupId` in an identity store.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.GetGroupId`
- CLI: `aws identitystore get-group-id`
- boto3: `get_group_id` (client `identitystore`)
- IAM actions: `identitystore:GetGroupId`, `sso-directory:GetGroupId`
- Read-only

Request (`GetGroupIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `AlternateIdentifier` | [AlternateIdentifier](shapes-1.md#alternateidentifier) | yes |  | A unique identifier for a user or group that is not the primary identifier. This value can be an identifier from an external identity provider (IdP) that is associated with the user, the group, or a unique attribute. For the unique attribute, the only valid path is `displayName`. |

Response (`GetGroupIdResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `GroupId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store. |
| `GroupArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the group in the identity store. For example, `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGroupMembershipId`

- Retrieves the `MembershipId` in an identity store.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.GetGroupMembershipId`
- CLI: `aws identitystore get-group-membership-id`
- boto3: `get_group_membership_id` (client `identitystore`)
- IAM actions: `identitystore:GetGroupMembershipId`, `sso-directory:ListGroupsForMember`, `sso-directory:ListGroupsForUser`
- Read-only

Request (`GetGroupMembershipIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `GroupId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store.<br>You can specify the group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `MemberId` | [MemberId](shapes-1.md#memberid) | yes |  | An object that contains the identifier of a group member. Setting the `UserID` field to the specific identifier for a user indicates that the user is a member of the group. |

Response (`GetGroupMembershipIdResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `MembershipId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a `GroupMembership` in an identity store. |
| `MembershipArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the group membership in the identity store. For example, `arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333`. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetUserId`

- Retrieves the `UserId` in an identity store.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.GetUserId`
- CLI: `aws identitystore get-user-id`
- boto3: `get_user_id` (client `identitystore`)
- IAM actions: `identitystore:GetUserId`, `sso-directory:GetUserId`
- Read-only

Request (`GetUserIdRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `AlternateIdentifier` | [AlternateIdentifier](shapes-1.md#alternateidentifier) | yes |  | A unique identifier for a user or group that is not the primary identifier. This value can be an identifier from an external identity provider (IdP) that is associated with the user, the group, or a unique attribute. For the unique attribute, the only valid paths are `userName` and `emails.value`. |

Response (`GetUserIdResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `UserId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a user in the identity store. |
| `UserArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the user in the identity store. For example, `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `IsMemberInGroups`

- Checks the user's membership in all requested groups and returns if the member exists in all queried groups.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.IsMemberInGroups`
- CLI: `aws identitystore is-member-in-groups`
- boto3: `is_member_in_groups` (client `identitystore`)
- IAM actions: `identitystore:IsMemberInGroups`, `sso-directory:IsMemberInGroup`, `sso-directory:IsMemberInGroups`
- Read-only

Request (`IsMemberInGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `MemberId` | [MemberId](shapes-1.md#memberid) | yes |  | An object containing the identifier of a group member. |
| `GroupIds` | list<string> | yes | length 1..100 | A list of identifiers for groups in the identity store.<br>You can specify each group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |

Response (`IsMemberInGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[GroupMembershipExistenceResult](shapes-1.md#groupmembershipexistenceresult)> |  | A list containing the results of membership existence checks. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroupMemberships`

- For the specified group in the specified identity store, returns the list of all `GroupMembership` objects and returns results in paginated form.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.ListGroupMemberships`
- CLI: `aws identitystore list-group-memberships`
- boto3: `list_group_memberships` (client `identitystore`)
- IAM actions: `identitystore:ListGroupMemberships`, `sso-directory:ListMembersInGroup`
- Paginated: inputToken `NextToken`, items `GroupMemberships`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListGroupMembershipsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `GroupId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store.<br>You can specify the group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to be returned per request. This parameter is used in all `List` requests to specify how many results to return in one page. |
| `NextToken` | string | no | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers`, `ListGroups` and `ListGroupMemberships` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Response (`ListGroupMembershipsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupMemberships` | list<[GroupMembership](shapes-1.md#groupmembership)> |  | A list of `GroupMembership` objects in the group. |
| `NextToken` | string | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers`, `ListGroups`, and `ListGroupMemberships` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroupMembershipsForMember`

- For the specified member in the specified identity store, returns the list of all `GroupMembership` objects and returns results in paginated form.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.ListGroupMembershipsForMember`
- CLI: `aws identitystore list-group-memberships-for-member`
- boto3: `list_group_memberships_for_member` (client `identitystore`)
- IAM actions: `identitystore:ListGroupMembershipsForMember`, `sso-directory:ListGroupsForMember`, `sso-directory:ListGroupsForUser`
- Paginated: inputToken `NextToken`, items `GroupMemberships`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListGroupMembershipsForMemberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `MemberId` | [MemberId](shapes-1.md#memberid) | yes |  | An object that contains the identifier of a group member. Setting the `UserID` field to the specific identifier for a user indicates that the user is a member of the group. |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to be returned per request. This parameter is used in all `List` requests to specify how many results to return in one page. |
| `NextToken` | string | no | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers`, `ListGroups`, and `ListGroupMemberships` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Response (`ListGroupMembershipsForMemberResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupMemberships` | list<[GroupMembership](shapes-1.md#groupmembership)> |  | A list of `GroupMembership` objects in the group for a specified member. |
| `NextToken` | string | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers`, `ListGroups`, and `ListGroupMemberships` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGroups`

- Lists all groups in the identity store. Returns a paginated list of complete `Group` objects. Filtering for a `Group` by the `DisplayName` attribute is deprecated. Instead, use the `GetGroupId` API action.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.ListGroups`
- CLI: `aws identitystore list-groups`
- boto3: `list_groups` (client `identitystore`)
- IAM actions: `identitystore:ListGroups`, `sso-directory:ListGroups`, `sso-directory:SearchGroups`
- Paginated: inputToken `NextToken`, items `Groups`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store, such as `d-1234567890`. In this example, `d-` is a fixed prefix, and `1234567890` is a randomly generated string that contains numbers and lower case letters. This value is generated at the time that a new identity store is created.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to be returned per request. This parameter is used in all `List` requests to specify how many results to return in one page. |
| `NextToken` | string | no | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers` and `ListGroups` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..1; deprecated: Using filters with ListGroups API is deprecated, please use GetGroupId API instead. | A list of `Filter` objects, which is used in the `ListUsers` and `ListGroups` requests. |

Response (`ListGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Groups` | list<[Group](shapes-1.md#group)> |  | A list of `Group` objects in the identity store. |
| `NextToken` | string | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers` and `ListGroups` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIdentityStores`

- Lists the identity stores that you have access to. This operation returns only the identity store ID and Amazon Resource Name (ARN) of each identity store. To obtain additional information about an identity store, call `DescribeIdentityStore`.<br>This operation returns results in paginated form. Use the `NextToken` parameter to retrieve additional pages of results.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.ListIdentityStores`
- CLI: `aws identitystore list-identity-stores`
- boto3: `list_identity_stores` (client `identitystore`)
- IAM actions: `identitystore:ListIdentityStores`
- Paginated: inputToken `NextToken`, items `IdentityStores`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListIdentityStoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return per request. This parameter is used in all `List` operations to specify how many results to return on one page. If you don't specify a value, the operation uses a default page size. |
| `NextToken` | string | no | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListIdentityStores` API operation. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Response (`ListIdentityStoresResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStores` | list<[IdentityStore](shapes-1.md#identitystore)> |  | A list of `IdentityStore` objects, each of which contains the identifiers for an identity store that you have access to. |
| `NextToken` | string | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListIdentityStores` API operation. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListUsers`

- Lists all users in the identity store. Returns a paginated list of complete `User` objects. Filtering for a `User` by the `UserName` attribute is deprecated. Instead, use the `GetUserId` API action.<br>Note:<br>If you have access to a member account, you can use this API operation from the member account. For more information, see [Limiting access to the identity store from member accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#limiting-access-from-member-accounts) in the IAM Identity Center User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.ListUsers`
- CLI: `aws identitystore list-users`
- boto3: `list_users` (client `identitystore`)
- IAM actions: `identitystore:ListUsers`, `sso-directory:ListUsers`, `sso-directory:SearchUsers`
- Paginated: inputToken `NextToken`, items `Users`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListUsersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store, such as `d-1234567890`. In this example, `d-` is a fixed prefix, and `1234567890` is a randomly generated string that contains numbers and lower case letters. This value is generated at the time that a new identity store is created.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `Extensions` | list<string> | no | length 1..10 | A collection of extension names indicating what extensions the service should retrieve alongside other user attributes. `aws:identitystore:enterprise` is the only supported extension name. |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to be returned per request. This parameter is used in all `List` requests to specify how many results to return in one page. |
| `NextToken` | string | no | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers` and `ListGroups` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..1; deprecated: Using filters with ListUsers API is deprecated, please use GetUserId API instead. | A list of `Filter` objects, which is used in the `ListUsers` and `ListGroups` requests. |

Response (`ListUsersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Users` | list<[User](shapes-1.md#user)> |  | A list of `User` objects in the identity store. |
| `NextToken` | string | length 1..65535; pattern `^[-a-zA-Z0-9+=/:_]*$` | The pagination token used for the `ListUsers` and `ListGroups` API operations. This value is generated by the identity store service. It is returned in the API response if the total results are more than the size of one page. This token is also returned when it is used in the API request to retrieve the next page of results. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateGroup`

- Updates the specified group metadata and attributes in the specified identity store.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.UpdateGroup`
- CLI: `aws identitystore update-group`
- boto3: `update_group` (client `identitystore`)
- IAM actions: `identitystore:UpdateGroup`, `sso-directory:UpdateGroup`, `sso-directory:UpdateGroupDisplayName`

Request (`UpdateGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `GroupId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store.<br>You can specify the group by ID or by Amazon Resource Name (ARN). For example, group ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE22222` or group ARN `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `Operations` | list<[AttributeOperation](shapes-1.md#attributeoperation)> | yes | length 1..100 | A list of `AttributeOperation` objects to apply to the requested group. These operations might add, replace, or remove an attribute. For more information on the attributes that can be added, replaced, or removed, see [Group](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Group.html). |
| `Revision` | string | no | length 1..64; pattern `^[0-9]+$` | The expected current revision of the group. When you provide this value, the update is applied only if it matches the current revision of the group in the identity store, which prevents you from overwriting concurrent changes. If the value doesn't match, the operation fails with a `ConflictException`. If you don't provide this value, the update is applied unconditionally. |

Response (`UpdateGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `GroupId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a group in the identity store. |
| `GroupArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the group in the identity store. For example, `arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222`. |
| `Revision` | string | length 1..64; pattern `^[0-9]+$` | The revision of the group after the requested update is applied. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateIdentityStore`

- Updates the configuration of the specified identity store, including its network configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.UpdateIdentityStore`
- CLI: `aws identitystore update-identity-store`
- boto3: `update_identity_store` (client `identitystore`)
- IAM actions: `identitystore:UpdateIdentityStore`

Request (`UpdateIdentityStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration to apply to the identity store. This controls whether access through a virtual private cloud (VPC) endpoint is required and the source VPCs and IP addresses that are allowed to access the identity store.<br>When you provide `NetworkConfiguration` in a request, the service performs a full replacement of the identity store's current network configuration with the values you specify. Any values that you omit are cleared. To preserve or change the allowed source VPCs or IP address ranges, include the complete set of values that you want in the request. To clear a list, omit it; an empty list is not accepted. |

Response (`UpdateIdentityStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `IdentityStoreArn` | string | length 62..93; pattern `^arn:aws[a-z-]*:identitystore::\d{12}:identitystore/(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of the identity store. For example, `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateUser`

- Updates the specified user metadata and attributes in the specified identity store.
- HTTP: `POST /` with `X-Amz-Target: AWSIdentityStore.UpdateUser`
- CLI: `aws identitystore update-user`
- boto3: `update_user` (client `identitystore`)
- IAM actions: `identitystore:UpdateUser`, `sso-directory:DisableUser`, `sso-directory:EnableUser`, `sso-directory:UpdateUser`, `sso-directory:UpdateUserName`

Request (`UpdateUserRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityStoreId` | string | yes | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store.<br>You can specify the identity store by ID or by Amazon Resource Name (ARN). For example, identity store ID `d-1234567890` or identity store ARN `arn:aws:identitystore::111122223333:identitystore/d-1234567890`. |
| `UserId` | string | yes | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a user in the identity store.<br>You can specify the user by ID or by Amazon Resource Name (ARN). For example, user ID `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111` or user ARN `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Operations` | list<[AttributeOperation](shapes-1.md#attributeoperation)> | yes | length 1..100 | A list of `AttributeOperation` objects to apply to the requested user. These operations might add, replace, or remove an attribute. For more information on the attributes that can be added, replaced, or removed, see [User](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_User.html). |
| `Revision` | string | no | length 1..64; pattern `^[0-9]+$` | The expected current revision of the user. When you provide this value, the update is applied only if it matches the current revision of the user in the identity store, which prevents you from overwriting concurrent changes. If the value doesn't match, the operation fails with a `ConflictException`. If you don't provide this value, the update is applied unconditionally. |

Response (`UpdateUserResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityStoreId` | string | length 1..93; pattern `^(arn:aws[a-z-]*:identitystore::\d{12}:identitystore/)?(d-[0-9a-f]{10}\|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$` | The globally unique identifier for the identity store. |
| `UserId` | string | length 1..100; pattern `^(arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/)?([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier for a user in the identity store. |
| `UserArn` | string | length 60..100; pattern `^arn:aws[a-z-]*:identitystore:::(user\|group\|membership)/([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The Amazon Resource Name (ARN) of the user in the identity store. For example, `arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |
| `Revision` | string | length 1..64; pattern `^[0-9]+$` | The revision of the user after the requested update is applied. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/identitystore/service/2020-06-15/identitystore-2020-06-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `ListGroups` says "Lists all groups in the identity store. Returns a paginated list of complete Group objects. Filtering for a Group by the DisplayName attribute is deprecated. Instead, use the GetGroupId API action." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: input members of the operation `ListGroups`: `Filters` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Using filters with ListGroups API is deprecated, please use GetGroupId API instead.").
- Mentions deprecation: the model description of the operation `ListUsers` says "Lists all users in the identity store. Returns a paginated list of complete User objects. Filtering for a User by the UserName attribute is deprecated. Instead, use the GetUserId API action." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: input members of the operation `ListUsers`: `Filters` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Using filters with ListUsers API is deprecated, please use GetUserId API instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/identitystore/2020-06-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/identitystore/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
